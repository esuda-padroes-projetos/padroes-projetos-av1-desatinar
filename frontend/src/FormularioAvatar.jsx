import React, { useState, useEffect } from "react";

export default function FormularioAvatar({ aoSubmeter, promptInicial = "", rotulo, desabilitado }) {
    const [prompt, setPrompt] = useState(promptInicial);

    // Atualiza o campo quando promptInicial mudar (edição)
    useEffect(() => {
        setPrompt(promptInicial);
    }, [promptInicial]);

    const aoEnviar = (e) => {
        e.preventDefault();
        aoSubmeter(prompt);
        setPrompt("");
    };

    return (
        <form onSubmit={aoEnviar} className="form-row">
            <input
                type="text"
                placeholder="Descreva o avatar"
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                required
                disabled={desabilitado}
            />
            <button type="submit" disabled={desabilitado}>{rotulo}</button>
        </form>
    );
}
