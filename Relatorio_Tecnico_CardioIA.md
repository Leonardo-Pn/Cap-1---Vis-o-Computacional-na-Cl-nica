# CardioIA – Fase 4: Visão Computacional em Imagens Médicas
## Relatório técnico breve

### Objetivo
Desenvolver um protótipo educacional que receba radiografias de tórax e classifique imagens em duas categorias (NORMAL ou PNEUMONIA), usando uma CNN treinada do zero e uma abordagem de Transfer Learning. A solução demonstra o fluxo de preparação, treinamento, avaliação e apresentação dos resultados.

### Dataset e preparação
Foi escolhido o dataset público Chest X-Ray Images (Pneumonia), disponibilizado no Kaggle, por possuir imagens organizadas em duas classes e ser adequado a uma tarefa inicial de classificação binária. As imagens são carregadas em RGB, redimensionadas para 224×224 pixels e divididas em conjuntos de treino, validação e teste conforme a estrutura fornecida pelo dataset. O carregamento em batches e o prefetch ajudam a otimizar o processamento. Para a CNN própria, os pixels são normalizados para o intervalo 0–1. Para VGG16, aplica-se o pré-processamento específico do modelo pré-treinado.

### Modelos
A CNN do zero contém camadas convolucionais com filtros progressivos, pooling, Global Average Pooling, dropout e uma saída sigmoide. Ela aprende características diretamente do conjunto de treinamento. O segundo modelo utiliza VGG16 pré-treinada no ImageNet, com a base convolucional congelada e uma cabeça classificadora adicionada. Essa estratégia reutiliza representações visuais previamente aprendidas e é útil quando há poucos dados rotulados.

### Avaliação
Os modelos são avaliados no conjunto de teste por acurácia, precisão, recall e F1-score, além da matriz de confusão. A classe positiva definida é PNEUMONIA. Recall indica a proporção de casos positivos identificados; precisão indica quanto das predições positivas estava correto; F1 combina precisão e recall. Em contexto médico, falsos negativos e falsos positivos têm impactos diferentes, por isso a análise não deve se limitar à acurácia. Os valores reais das métricas devem ser inseridos após a execução do notebook; não foram inventados resultados.

### Ética, governança e limitações
Datasets públicos podem ter desequilíbrio entre classes, baixa representatividade de populações, diferenças entre equipamentos e instituições, ou possíveis artefatos que o modelo aprenda. Se atributos demográficos ou IDs de paciente não forem fornecidos, não é possível realizar auditoria demográfica completa ou garantir separação por paciente. Mitigações incluem documentar a origem e limitações dos dados, analisar métricas por subgrupo quando metadados confiáveis estiverem disponíveis, evitar vazamento de imagens do mesmo paciente entre splits, validar em dados externos e obter revisão especializada. O protótipo não é destinado a uso clínico, diagnóstico, triagem ou tratamento.

### Conclusão
O projeto demonstra um pipeline reproduzível de visão computacional aplicado a imagens médicas simuladas, comparando CNN própria e Transfer Learning. A interface Streamlit torna a saída mais acessível, mas a predição é apenas experimental. Para evoluir, recomenda-se fine-tuning controlado, ROC-AUC, análise de calibração, validação externa, versionamento dos dados/modelos e avaliação de fairness.
