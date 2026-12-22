"""Register TP8-specific model and quantization classes for this launch."""

def register():
    from vllm.model_executor.layers.quantization import register_quantization_config
    from vllm.model_executor.models import ModelRegistry

    from hy4_tp8_model import HY4TP8W4A8Config

    register_quantization_config(HY4TP8W4A8Config.get_name())(HY4TP8W4A8Config)
    ModelRegistry.register_model("HYV4TP8VLForConditionalGeneration",
                                 "hy4_tp8_model:HYV4TP8VLForConditionalGeneration")
    ModelRegistry.register_model("HYV4TP8ForCausalLM", "hy4_tp8_model:HYV4TP8ForCausalLM")
