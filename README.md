# EIPose

Repositorio destinado al almacenaje del código asociado a la construcción de un sistema de conteo y evaluación del movimimento de sit-stand

## Instalación

Se asume que el entorno virtual usado usa una versión de python de 3.8.20

```bash
git clone https://github.com/Shillianne/EIPose.git
cd EIPose
pip install "pip==23.3.2" setuptools wheel
# pip install "numpy==1.26.4" "scipy==1.11.4"
pip install "torch==2.1.0" "torchvision==0.16.0" --index-url https://download.pytorch.org/whl/cu121
# pip install setuptools==80.9.0
pip install "mmcv==2.2.0" --find-links https://download.openmmlab.com/mmcv/dist/cu121/torch2.1.0/index.html
pip install einops
pip install importlib_metadata
pip install --no-build-isolation "git+https://github.com/mattloper/chumpy@9b045ff5d6588a24a0bab52c83f032e2ba433e17"
pip install "mmengine==0.10.5" "mmpose==1.3.2" "mmdet==3.2.0" "opencv-python==4.10.0.84"
git clone https://github.com/b-arac/rtmpose3d.git
cd rtmpose3d
pip install -v -e . --no-deps
cd ..
git clone https://github.com/open-mmlab/mmaction2.git
cd mmaction2
pip install -v -e .
```
