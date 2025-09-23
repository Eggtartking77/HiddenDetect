# MM-Det-PureLLM Docker 环境构建文件
# 基于 Ubuntu 22.04 和 CUDA 12.4

FROM nvidia/cuda:12.4.0-devel-ubuntu22.04

# 设置环境变量
ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Asia/Shanghai
ENV PYTHON_VERSION=3.10.18
ENV CONDA_DIR=/opt/conda
ENV PATH=$CONDA_DIR/bin:$PATH

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    locales=2.35-0ubuntu3.10 \
    git-lfs=3.0.2-1ubuntu0.3 \
    wget=1.21.2-2ubuntu1.1 \
    g++=4:11.2.0-1ubuntu1 \
    gcc=4:11.2.0-1ubuntu1 \
    build-essential \
    cmake \
    pkg-config \
    libssl-dev \
    ca-certificates \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

# 安装 Miniconda
RUN wget https://mirrors.tuna.tsinghua.edu.cn/anaconda/miniconda/Miniconda3-latest-Linux-x86_64.sh -O miniconda.sh \
    && bash miniconda.sh -b -p $CONDA_DIR \
    && rm miniconda.sh

# 配置conda使用清华镜像
RUN echo "channels:\n  - defaults\nshow_channel_urls: true\ndefault_channels:\n  - https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main\n  - https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/r\n  - https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/msys2\ncustom_channels:\n  conda-forge: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud\n  pytorch: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud" > ~/.condarc

RUN conda clean -i

# 创建conda环境
RUN conda create -n mmdet-qwen-vllm python=3.10.18 -y

# 激活 conda 环境并设置环境变量
ENV PATH=$CONDA_DIR/envs/mmdet-qwen-vllm/bin:$PATH
RUN echo "source activate mmdet-qwen-vllm" >> ~/.bashrc

# 安装 Python 依赖包
RUN pip install --no-cache-dir \
    torch==2.7.1

RUN pip install --no-cache-dir \
    torchvision==0.22.1 \
    torchaudio==2.7.1 \
    vllm==0.10.1.1 \
    flash-attn==2.8.3 \
    flashinfer-python==0.3.1 \
    opencv-python==4.12.0.88 \
    tensorboard==2.20.0 \
    nvidia-ml-py==13.580.82 \
    transformers==4.56.1 \
    nvidia-ml-py3==7.352.0 \
    tqdm \
    scikit-learn \
    numpy \
    Pillow \
    accelerate 

# 设置工作目录
WORKDIR /workspace/MM-Det-PureLLM

# 设置默认命令
CMD ["/bin/bash"]



完整的docker file