1. Environment preparation
```shell
conda create -n sc4002 python=3.10 -y
conda activate sc4002
conda install pytorch==1.8.0 torchtext==0.4.0 -c pytorch -y
conda install -c conda-forge scikit-learn spacy matplotlib -y
conda install "numpy<2" -c conda-forge -y
python -m spacy download en_core_web_sm
```