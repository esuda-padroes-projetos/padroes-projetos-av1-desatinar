import axios from "axios";

const URL_BASE = "http://localhost:5000";

export const listarAvatares = async () => {
    const resposta = await axios.get(`${URL_BASE}/avatares`);
    return resposta.data;
};

export const criarAvatar = async (prompt) => {
    const resposta = await axios.post(`${URL_BASE}/avatares`, { prompt });
    return resposta.data;
};

export const editarAvatar = async (id, prompt) => {
    const resposta = await axios.put(`${URL_BASE}/avatares/${id}`, { prompt });
    return resposta.data;
};

export const deletarAvatar = async (id) => {
    const resposta = await axios.delete(`${URL_BASE}/avatares/${id}`);
    return resposta.data;
};