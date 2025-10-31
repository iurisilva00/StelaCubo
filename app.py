import streamlit as st
from dataclasses import dataclass

# --- MODELO DE DADOS (Equivalente ao Product do Flutter) ---
@dataclass
class Product:
    id: str
    name: str
    description: str
    price: float
    imageUrl: str

# --- DADOS MOCK (Mesmos 10 produtos) ---
mockProducts = [
    Product(
        id='1',
        name='Central Multimídia Compass 2018',
        description='Peça 100% recondicionada. Certificação Cubo Reverso Nível A. Todos os conectores testados. Tela sem arranhões.',
        price=1850.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_727376-MLB42171500057_062020-O.jpg',
    ),
    Product(
        id='2',
        name='Módulo de Injeção Renegade 1.8',
        description='Módulo recondicionado com software atualizado (versão 2021). Garantia de 6 meses. Plug and play.',
        price=980.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_918511-MLB44926522818_022021-O.jpg',
    ),
    Product(
        id='3',
        name='Painel de Instrumentos (Cluster) Toro',
        description='Display LCD novo, iluminação de LED revisada. Zerado, sem falhas. Compatível com modelos 2017-2019.',
        price=1200.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_857640-MLB49847146033_052022-O.jpg',
    ),
    Product(
        id='4',
        name='Farol Full LED Esquerdo Compass 2019',
        description='Bloco óptico completo. LEDs 100% funcionais. Carcaça e lentes polidas, sem infiltração. Qualidade de novo.',
        price=2100.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_903912-MLB48946950073_012022-O.jpg',
    ),
    Product(
        id='5',
        name='Sensor de Estacionamento Jeep',
        description='Kit completo com 4 sensores traseiros. Instalação direta, sem corte de fiação. Compatível com Renegade e Compass.',
        price=320.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_694013-MLB45678901234_042021-O.jpg',
    ),
    Product(
        id='6',
        name='Módulo de Ar Condicionado Fiat Toro',
        description='Recondicionado e testado em bancada. Todos os atuadores funcionando. Garantia de 90 dias.',
        price=650.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_887654-MLB51234567890_092022-O.jpg',
    ),
    Product(
        id='7',
        name='Câmera de Ré Original Compass',
        description='Câmera OEM com guia dinâmica. Resolução HD. Testada e com 1 ano de garantia.',
        price=420.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_123456-MLB67890123456_112021-O.jpg',
    ),
    Product(
        id='8',
        name='Unidade de Comando HVAC Jeep',
        description='Controle climático digital recondicionado. Display sem defeitos. Plug and play.',
        price=890.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_345678-MLB78901234567_072022-O.jpg',
    ),
    Product(
        id='9',
        name='Módulo de Porta Motorista Renegade',
        description='Com todos os comandos: vidros, travas, retrovisores. Firmware atualizado. Testado 100%.',
        price=720.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_567890-MLB89012345678_032022-O.jpg',
    ),
    Product(
        id='10',
        name='Bobina de Ignição Fiat 1.8',
        description='Jogo com 4 bobinas novas (marca Bosch). Ideal para substituição preventiva ou corretiva.',
        price=280.00,
        imageUrl='https://http2.mlstatic.com/D_NQ_NP_678901-MLB90123456789_122021-O.jpg',
    ),
]

# --- CORES E ESTILOS (Injetados com CSS) ---
# O Streamlit usa Markdown para injetar CSS
# Isso recria o estilo dos seus Cards e Botões do Flutter
APP_STYLE = """
<style>
    /* Cor primária (Azul Stellantis) */
    :root {
        --primary-color: #002366;
    }

    /* Estilo do Botão Principal (Comprar Agora) */
    div[data-testid="stButton"] > button {
        background-color: var(--primary-color);
        color: white;
        border: none;
        padding: 12px 28px;
        border-radius: 8px;
        font-weight: bold;
    }

    /* Remove o fundo dos botões da grade (Ver detalhes) */
    .stButton button {
        background-color: transparent !important;
        color: var(--primary-color) !important;
        border: 1px solid var(--primary-color) !important;
        padding: 8px 16px !important;
        border-radius: 8px !important;
        font-weight: bold;
    }
    
    .stButton button:hover {
        background-color: var(--primary-color) !important;
        color: white !important;
    }

    /* Estilo do Preço */
    .price-small {
        font-size: 1.1em;
        font-weight: bold;
        color: var(--primary-color);
        margin-bottom: 10px;
    }
    .price-large {
        font-size: 1.5em;
        font-weight: bold;
        color: var(--primary-color);
    }
    
    /* Grade Responsiva (Equivalente ao LayoutBuilder + GridView) */
    .product-grid {
        display: grid;
        /* Cria colunas de 280px, preenchendo o espaço (auto-fill) */
        grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
        gap: 24px;
    }

    /* Estilo do Card (Equivalente ao Card/Decoration) */
    .product-card {
        border: 1px solid #E0E0E0;
        border-radius: 12px;
        padding: 16px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        transition: all 0.2s ease-in-out;
    }
    .product-card:hover {
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        transform: translateY(-2px);
    }
    
    /* Garante que a imagem se ajuste ao card */
    .product-card img {
        width: 100%;
        height: 200px;
        object-fit: contain; /* 'contain' é melhor que 'cover' para peças */
        border-radius: 8px;
        margin-bottom: 12px;
    }
</style>
"""

st.set_page_config(page_title="Cubo Reverso", layout="wide")
st.markdown(APP_STYLE, unsafe_allow_html=True)


# --- NAVEGAÇÃO (Gerenciamento de Estado) ---
# Usamos o st.session_state para saber qual tela mostrar

if "selected_product_id" not in st.session_state:
    st.session_state.selected_product_id = None

# Funções de callback para "navegar"
def select_product(product_id):
    st.session_state.selected_product_id = product_id

def show_grid():
    st.session_state.selected_product_id = None


# --- RENDERIZAÇÃO DAS TELAS (Condicional) ---

# TELA 2: DETALHES DO PRODUTO
if st.session_state.selected_product_id:
    
    # Encontra o produto selecionado
    try:
        product = next(p for p in mockProducts if p.id == st.session_state.selected_product_id)
    except StopIteration:
        st.error("Produto não encontrado!")
        show_grid()
        st.stop()

    # Botão de Voltar
    st.button("← Voltar para a loja", on_click=show_grid)
    
    col1, col2 = st.columns([1, 1])

    with col1:
        st.image(product.imageUrl, use_column_width=True)

    with col2:
        st.title(product.name)
        st.markdown(f'<p class="price-large">R$ {product.price:,.2f}</p>', unsafe_allow_html=True)
        st.write(product.description)
        st.divider()
        
        if st.button("Comprar Agora", key=f"buy_{product.id}"):
            st.toast(f"{product.name} adicionado ao carrinho!")
            # Aqui você adicionaria a lógica de carrinho

# TELA 1: HOME (GRADE DE PRODUTOS)
else:
    # --- DRAWER (Sidebar) ---
    with st.sidebar:
        st.image("assets\Gemini_Generated_Image_bkrw54bkrw54bkrw.png", width=150)
        st.title("Menu")
        if st.button("Meu Carrinho 🛒"):
            st.toast("Funcionalidade em desenvolvimento")

    # --- Corpo da Página ---
    st.image("assets\Gemini_Generated_Image_bkrw54bkrw54bkrw.png", width=200)
    st.title("Peças Recondicionadas Certificadas")
    
    # Abrimos um container para a nossa grade de CSS
    st.markdown('<div class="product-grid">', unsafe_allow_html=True)
    
    # Iteramos pelos produtos
    for product in mockProducts:
        # Cada 'st.container' vira um 'product-card' graças ao CSS
        with st.container():
            st.markdown(f'<div class="product-card">', unsafe_allow_html=True)
            
            st.image(product.imageUrl.strip()) # .strip() para remover espaços
            st.subheader(product.name)
            st.markdown(f'<p class="price-small">R$ {product.price:,.2f}</p>', unsafe_allow_html=True)
            
            # Botão para "navegar"
            st.button(
                "Ver detalhes", 
                key=f"view_{product.id}", 
                on_click=select_product, 
                args=(product.id,)
            )
            
            st.markdown('</div>', unsafe_allow_html=True)
            
    st.markdown('</div>', unsafe_allow_html=True)