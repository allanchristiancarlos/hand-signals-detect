FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    wget \
    curl \
    zsh \
    build-essential \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

# Set workdir
WORKDIR /workspace

# Install Oh My Zsh for root non-interactively and create aliases placeholder
ENV RUNZSH=no CHSH=no ZSH=/root/.oh-my-zsh
RUN sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" || true \
    && echo "# Placeholder for host git aliases" > /root/.git_aliases \
    && if [ -f /root/.zshrc ]; then grep -qxF 'source ~/.git_aliases' /root/.zshrc || echo 'source ~/.git_aliases' >> /root/.zshrc; else echo 'source ~/.git_aliases' > /root/.zshrc; fi
