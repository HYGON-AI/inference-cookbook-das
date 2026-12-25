"""Isolated decode-only CUDA Graph experiment on gfx938 TP8."""
import torch
from hcu_vllm_das.hy4_constructor import bind_constructor
from hcu_vllm_das.models.hy4_standard.vl_model import HYV4VLForConditionalGeneration
from hcu_vllm_das.models.hy_v4_flash.aiter_w4a8_moe import HYV4FlashAiterW4A8Method
from hcu_vllm_das.models.hy_v4_flash.quantization import (
    _validate_aiter_w4a8_weight_residency,
    validate_flash_quant_parallelism,
)
from hcu_vllm_das.models.hy_v4_flash.w4a8 import (
    HYV4FlashChannelW4A8Method,
    HYV4FlashW4A8Config,
)
from vllm.model_executor.layers.fused_moe import RoutedExperts

from hy4_tp8_model import HY4TP8W4A8Config, HYV4TP8VLForConditionalGeneration


def validate_graph_execution(config):
    validate_flash_quant_parallelism(config)
    if (
        config.parallel_config.tensor_parallel_size != 8
        or not config.use_v2_model_runner
        or config.model_config.enforce_eager
        or config.compilation_config.cudagraph_mode.name != "FULL_DECODE_ONLY"
        or config.compilation_config.mode.name != "NONE"
        or config.kernel_config.moe_backend != "aiter"
        or config.kv_transfer_config is not None
        or config.speculative_config is not None
    ):
        raise ValueError("Expected ordinary TP8 with V2, AITER and FULL_DECODE_ONLY")
    return True


def validate_graph_model(config):
    validate_graph_execution(config)
    multimodal = config.model_config.get_multimodal_config()
    if any(multimodal.get_limit_per_prompt(kind) for kind in ("image", "video")):
        raise ValueError("This graph experiment is configured for text")
    return "standalone_tp8_graph"


class HYV4TP8GraphVLForConditionalGeneration(HYV4TP8VLForConditionalGeneration):
    __init__ = bind_constructor(
        HYV4VLForConditionalGeneration.__init__, {"validate_vl_runtime": validate_graph_model}
    )


_create_graph_weights = bind_constructor(
    HYV4FlashChannelW4A8Method.create_weights,
    {"validate_w4a8_execution": validate_graph_execution},
)


class TP8GraphAiterMethod(HYV4FlashAiterW4A8Method):
    def create_weights(self, layer, *args, **kwargs):
        from vllm.config import get_current_vllm_config

        self._raw_offload = _validate_aiter_w4a8_weight_residency(get_current_vllm_config())
        if self._raw_offload:
            raise ValueError("The TP8 graph experiment requires resident expert weights")
        return _create_graph_weights(self, layer, *args, **kwargs)

    def process_weights_after_loading(self, layer):
        properties = torch.cuda.get_device_properties(layer.w13_weight_packed.device)
        arch = properties.gcnArchName.split(":")[0]
        if (self.moe.tp_size, arch, properties.multi_processor_count) != (8, "gfx938", 64):
            raise ValueError("This capture experiment targets gfx938/64CU TP8")
        # Reuse AITER's resident INT4 packing before the local capture experiment.
        self._graph_admitted = False
        try:
            super().process_weights_after_loading(layer)
        finally:
            self._graph_admitted = True


class HY4TP8GraphW4A8Config(HY4TP8W4A8Config):
    @classmethod
    def get_name(cls):
        return "hcu_hy4_tp8_graph_w4a8"

    def get_quant_method(self, layer, prefix):
        if isinstance(layer, RoutedExperts):
            if not hasattr(self, "_tp_experts"):
                self._tp_experts = HYV4FlashW4A8Config.for_moe(self)
            self._tp_experts.get_quant_method(layer, prefix)
            return TP8GraphAiterMethod(layer.moe_config)
        return super().get_quant_method(layer, prefix)


def register():
    from vllm.model_executor.layers.quantization import register_quantization_config
    from vllm.model_executor.models import ModelRegistry

    register_quantization_config(HY4TP8GraphW4A8Config.get_name())(HY4TP8GraphW4A8Config)
    ModelRegistry.register_model(
        "HYV4TP8GraphVLForConditionalGeneration",
        "hy4_tp8_graph:HYV4TP8GraphVLForConditionalGeneration",
    )
