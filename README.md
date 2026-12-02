# CardioIA Fase 4 — protótipo educacional

## Arquivos
- `CardioIA_Fase4_VisaoComputacional.ipynb`: pipeline de dataset, pré-processamento, CNN, VGG16, métricas, matriz de confusão e fairness checklist.
- `app.py`: interface Streamlit para inferência local com modelo Keras salvo.
- `Relatorio_Tecnico_CardioIA.md`: relatório curto para adaptar após executar os experimentos.
- `requirements.txt`: dependências.

## Dataset
Baixe o dataset Kaggle **Chest X-Ray Images (Pneumonia)** e extraia com a estrutura:
```
chest_xray/
  train/NORMAL/
  train/PNEUMONIA/
  val/NORMAL/
  val/PNEUMONIA/
  test/NORMAL/
  test/PNEUMONIA/
```
No notebook, ajuste `DATA_DIR` para a pasta correta.

## Executar no Google Colab
1. Abra o notebook no Colab.
2. Faça upload do notebook para sua conta Google Drive e abra.
3. Baixe o dataset de fonte pública e extraia no Colab; ajuste `DATA_DIR`.
4. Execute as células em sequência; GPU é recomendada.
5. Salve os modelos gerados `.keras` e registre as métricas reais do teste.

## Rodar a interface local
Após treinar e salvar `cardioia_cnn.keras`:
```bash
pip install -r requirements.txt
streamlit run app.py
```
