'use client';
import { useState } from 'react';

export default function Cadastro() {
    const [nome, setNome] = useState('');
    const [email, setEmail] = useState('');
    const [senha, setSenha] = useState('');

    const handleSubmit = (e: React.FormEvent) => {
    };

    return (
        <div className="min-h-screen flex items-center justify-center bg-gray-100">
        <div className="bg-white p-8 rounded shadow-md w-full max-w-md">
            <h2 className="text-2xl font-bold mb-6 text-center text-black">Cadastro</h2>
            <form onSubmit={handleSubmit} className="space-y-4">
            <div>
                <label className="block text-sm font-medium mb-1 text-black" htmlFor="nome">
                Nome
                </label>
                <input
                type="text"
                id="nome"
                value={nome}
                onChange={(e) => setNome(e.target.value)}
                className="w-full px-3 py-2 border rounded"
                required
                />
            </div>
            <div>
                <label className="block text-sm font-medium mb-1 text-black" htmlFor="senha">
                Senha
                </label>
                <input
                type="password"
                id="senha"
                value={senha}
                onChange={(e) => setSenha(e.target.value)}
                className="w-full px-3 py-2 border rounded"
                required
                />
            </div>
            <div>
                <label htmlFor="foto" className="block text-sm font-medium mb-1 text-black">
                Captura de Face
                </label>
                <input
                id="foto"
                type="file"
                className="hidden"
                />
            </div>
            <button
                type="submit"
                className="w-full bg-blue-500 text-white py-2 rounded hover:bg-blue-600 transition duration-200"
            >
                Cadastrar
            </button>
            </form>
        </div>
        </div>
    );
}