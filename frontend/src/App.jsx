import { useEffect, useState } from "react";
import GaleriaAvatares from "./GaleriaAvatares";
import FormularioAvatar from "./FormularioAvatar";
import { listarAvatares, criarAvatar, editarAvatar, deletarAvatar } from "./api";
import "./App.css"

export default function App() {
  const [avatares, setAvatares] = useState([]);
  const [editando, setEditando] = useState(null);
  const [carregando, setCarregando] = useState(true);
  const [carregandoFormulario, setCarregandoFormulario] = useState(false);
  const [erro, setErro] = useState("");

  function carregarAvatares() {
    setCarregando(true);
    listarAvatares()
      .then(setAvatares)
      .catch(() => setErro("Erro ao carregar avatares."))
      .finally(() => setCarregando(false));
  }

  useEffect(() => {
    carregarAvatares();
  }, []);

  function aoCriar(prompt) {
    setCarregandoFormulario(true);
    criarAvatar(prompt)
      .then(carregarAvatares)
      .catch(() => setErro("Erro ao criar avatar."))
      .finally(() => setCarregandoFormulario(false));
  }

  function aoEditar(id, prompt) {
    setCarregandoFormulario(true);
    editarAvatar(id, prompt)
      .then(() => {
        setEditando(null);
        carregarAvatares();
      })
      .catch(() => setErro("Erro ao editar avatar."))
      .finally(() => setCarregandoFormulario(false));
  }

  function aoDeletar(id) {
    if (window.confirm("Deseja excluir este avatar?")) {
      setCarregando(true);
      deletarAvatar(id)
        .then(carregarAvatares)
        .catch(() => setErro("Erro ao deletar avatar."))
        .finally(() => setCarregando(false));
    }
  }

  return (
    <div className="app-container">
      <h1>Galeria de Avatares Pixelados</h1>
      {erro && <div className="error-message">{erro}</div>}
      {carregandoFormulario && (
        <div style={{ marginBottom: 16, display: 'flex', alignItems: 'center', gap: 10 }}>
          <span className="spinner" />
          <span>Gerando avatar, isso pode levar alguns segundos...</span>
        </div>
      )}
      {editando ? (
        <FormularioAvatar
          aoSubmeter={(prompt) => aoEditar(editando.id, prompt)}
          promptInicial={editando.prompt}
          rotulo="Salvar Alteração"
          desabilitado={carregandoFormulario}
        />
      ) : (
        <FormularioAvatar
          aoSubmeter={aoCriar}
          rotulo="Criar Avatar"
          desabilitado={carregandoFormulario}
        />
      )}
      {carregando ? (
        <div style={{ marginTop: 40, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
          <span className="spinner" />
          <span style={{ marginTop: 18, fontSize: 18, color: '#6366f1' }}>Carregando avatares...</span>
        </div>
      ) : (
        <GaleriaAvatares
          avatares={avatares}
          aoEditar={avatar => setEditando(avatar)}
          aoDeletar={aoDeletar}
        />
      )}
    </div>
  );
}