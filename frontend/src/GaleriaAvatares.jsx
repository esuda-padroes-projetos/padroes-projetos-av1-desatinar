import React from "react";

export default function GaleriaAvatares({ avatares = [], aoEditar, aoDeletar }) {
    return (
        <div className="avatar-gallery">
            {avatares.map((avatar) => (
                <div key={avatar.id} className="avatar-card">
                    <img
                        src={`http://localhost:5000/${avatar.url_imagem}`}
                        alt={avatar.prompt}
                    />
                    <div className="prompt">{avatar.prompt}</div>
                    <div style={{ display: 'flex', gap: 8 }}>
                        <button onClick={() => aoEditar(avatar)} style={{ background: '#FAB900', color: '#1F1B20', fontWeight: 700 }}>Editar</button>
                        <button onClick={() => aoDeletar(avatar.id)} style={{ background: '#991915', color: '#fff', fontWeight: 700 }}>Excluir</button>
                    </div>
                </div>
            ))}
        </div>
    );
}
