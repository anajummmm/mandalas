const API_URL = "http://127.0.0.1:5000/api";

async function carregarDestaques() {
    try {
        const resposta = await fetch(`${API_URL}/destaques`);
        const destaques = await resposta.json();
        const gridDestaques = document.querySelector("#destaques .grid");
        gridDestaques.innerHTML = "";

        destaques.forEach(destaque => {
            const card = document.createElement("div");
            card.className = "card";
            card.innerHTML = `
                <h3>${destaque.titulo}</h3>
                <p>${destaque.descricao}</p>
            `;
            gridDestaques.appendChild(card);
        });
    } catch (erro) {
        console.error("Erro ao carregar destaques:", erro);
    }
}

async function carregarProdutos() {
    try {
        const resposta = await fetch(`${API_URL}/produtos`);
        const produtos = await resposta.json();
        const gridProdutos = document.querySelector("#produtos .grid");
        gridProdutos.innerHTML = "";

        produtos.forEach(produto => {
            const item = document.createElement("div");
            item.className = "produto-card";

            item.innerHTML = `
                <img src="${produto.imagem_url}" alt="${produto.nome}">
                <h3>${produto.nome}</h3>
                <p>${produto.descricao}</p>
                <p><strong>Categoria:</strong> ${produto.categoria_nome}</p>
                <span class="preco">R$ ${produto.preco.toFixed(2)}</span>
            `;

            gridProdutos.appendChild(item);
        });
    } catch (erro) {
        console.error("Erro ao carregar produtos:", erro);
    }
}

async function carregarAvaliacoes() {
    try {
        const resposta = await fetch(`${API_URL}/avaliacoes`);
        const avaliacoes = await resposta.json();
        const listaAvaliacoes = document.querySelector(".avaliacoes-list");
        listaAvaliacoes.innerHTML = "";

        avaliacoes.forEach(avaliacao => {
            const card = document.createElement("div");
            card.className = "avaliacao-card";
            
            // Criar estrelas baseadas na nota
            let estrelas = "";
            for (let i = 1; i <= 5; i++) {
                estrelas += i <= avaliacao.nota ? "★" : "☆";
            }
            
            card.innerHTML = `
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <strong>${avaliacao.nome_cliente}</strong>
                    <span style="color: #ffc107; font-size: 1.2rem;">${estrelas}</span>
                </div>
                <p><em>Produto: ${avaliacao.produto_nome}</em></p>
                <p>${avaliacao.comentario}</p>
                <small>${new Date(avaliacao.data).toLocaleDateString('pt-BR')}</small>
            `;
            listaAvaliacoes.appendChild(card);
        });
    } catch (erro) {
        console.error("Erro ao carregar avaliações:", erro);
    }
}

// Função para inicializar tudo
async function inicializar() {
    await carregarDestaques();
    await carregarProdutos();
    await carregarAvaliacoes();
}

// Executar quando a página carregar
document.addEventListener('DOMContentLoaded', inicializar);