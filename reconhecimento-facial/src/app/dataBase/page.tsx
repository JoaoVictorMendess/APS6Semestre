"use client";
import { useEffect, useState } from "react";

type Usuario = {
  nome: string;
};

type DadoSaude = {
  id: number;
  uf: string;
  casos: number;
  obitos: number;
};

export default function DataBase() {
  const [usuario, setUsuario] = useState<Usuario>({ nome: "João" });
  const [dados, setDados] = useState<DadoSaude[]>([]);

  useEffect(() => {
    const dadosPublicos: DadoSaude[] = [
      { id: 1, uf: "SP", casos: 500000, obitos: 12000 },
      { id: 2, uf: "RJ", casos: 300000, obitos: 9000 },
      { id: 3, uf: "MG", casos: 200000, obitos: 5000 },
      { id: 4, uf: "BA", casos: 150000, obitos: 4000 },
    ];
    setDados(dadosPublicos);
  }, []);

  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="bg-white p-6 rounded shadow-md mb-8 max-w-md mx-auto text-center">
        <h2 className="text-2xl font-bold text-black">Olá, {usuario.nome}!</h2>
        <p className="text-gray-600 mt-2 text-black">Aqui estão os dados do Ministério da Saúde:</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 max-w-6xl mx-auto">
        {dados.map((item) => (
          <div
            key={item.id}
            className="bg-white p-4 rounded shadow hover:shadow-md transition text-black"
          >
            <h3 className="font-bold text-lg">{item.uf}</h3>
            <p className="text-gray-700">Casos: {item.casos.toLocaleString()}</p>
            <p className="text-red-500 font-semibold">Óbitos: {item.obitos.toLocaleString()}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
