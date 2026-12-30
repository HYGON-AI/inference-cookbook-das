"""TP8 composition using the installed HY4 checkpoint loaders and W4A8 experts."""
from hcu_vllm_das.hy4_constructor import bind_constructor
from hcu_vllm_das.models.hy4_standard.model import (
    HYV4ForCausalLM,
    HYV4StandardModel,
    _BOUND_MODEL_INIT,
    require_execution_mode,
)
from hcu_vllm_das.models.hy4_standard.vl_model import HYV4VLForConditionalGeneration
from hcu_vllm_das.models.hy_v4_flash.aiter_w4a8_moe import HYV4FlashAiterW4A8Config
from hcu_vllm_das.models.hy_v4_flash.quantization import validate_flash_quant_parallelism
from hcu_vllm_das.quantization.hy4_ct_policy import accepts_checkpoint
from hcu_vllm_das.quantization.hy4_ct_w4a8 import HcuHY4CTW4A8Config
from vllm.model_executor.layers.fused_moe import RoutedExperts
from vllm.models.hy_v4.amd.model import HYV4ForCausalLM as NativeHYV4ForCausalLM
from vllm.v1.worker.gpu.model_states.default import DefaultModelState


def validate_tp8(config):
    require_execution_mode(config)
    validate_flash_quant_parallelism(config)
    if (
        config.parallel_config.tensor_parallel_size != 8
        or config.kv_transfer_config is not None
        or config.speculative_config is not None
    ):
        raise ValueError("Expected an eager, standalone HY4 TP8 engine")
    multimodal = config.model_config.get_multimodal_config()
    if any(multimodal.get_limit_per_prompt(kind) for kind in ("image", "video")):
        raise ValueError("This TP8 entry point is configured for text")
    return "standalone_tp8"


class HYV4TP8Backbone(HYV4StandardModel):
    def __init__(self, *, vllm_config, prefix=""):
        _BOUND_MODEL_INIT(self, vllm_config=vllm_config, prefix=prefix)
        self.dfly_enabled = False


class HYV4TP8ForCausalLM(HYV4ForCausalLM):
    __init__ = bind_constructor(
        NativeHYV4ForCausalLM.__init__, {"HYV4Model": HYV4TP8Backbone}
    )


class HYV4TP8VLForConditionalGeneration(HYV4VLForConditionalGeneration):
    language_model_architecture = "HYV4TP8ForCausalLM"
    __init__ = bind_constructor(
        HYV4VLForConditionalGeneration.__init__, {"validate_vl_runtime": validate_tp8}
    )

    def get_model_state_cls(self):
        return DefaultModelState


class HY4TP8W4A8Config(HcuHY4CTW4A8Config):
    @classmethod
    def get_name(cls):
        return "hcu_hy4_tp8_w4a8"

    @classmethod
    def override_quantization_method(cls, hf_quant_cfg, user_quant, hf_config=None):
        if user_quant == cls.get_name() and accepts_checkpoint(
            hf_quant_cfg, "compressed-tensors", hf_config
        ):
            return cls.get_name()
        return None

    def get_quant_method(self, layer, prefix):
        if isinstance(layer, RoutedExperts):
            if not hasattr(self, "_tp_experts"):
                self._tp_experts = HYV4FlashAiterW4A8Config.for_moe(self)
            return self._tp_experts.get_quant_method(layer, prefix)
        return super().get_quant_method(layer, prefix)
