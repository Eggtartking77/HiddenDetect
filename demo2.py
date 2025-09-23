from vllm import LLM

vllm_path = "./Qwen2.5-VL-7B-Instruct-AWQ"

_llm_model = LLM(
    model=vllm_path,
    max_model_len=4096,
    gpu_memory_utilization=0.85,
    # tensor_parallel_size=torch.cuda.device_count()
)
responses = _llm_model.generate("你好",
    # sampling_params=sampling_params,
    # use_tqdm=(get_config()["log_level"].upper() == "DEBUG")
)
print("###", responses)