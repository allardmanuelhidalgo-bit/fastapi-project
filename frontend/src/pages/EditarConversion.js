import { useEffect, useState } from "react";
import { obtenerConversion, actualizarConversion } from "../api/temperatura";
import { useParams, useNavigate } from "react-router-dom";

export default function EditarConversion() {
  const { id } = useParams();
  const navigate = useNavigate();

  const [temp, setTemp] = useState("");
  const [tipo, setTipo] = useState("");

  useEffect(() => {
    const cargar = async () => {
      const data = await obtenerConversion(id);
      setTemp(data.temperatura_original);
      setTipo(data.tipo);
    };
    cargar();
  }, [id]);

  const convertir = () => {
    if (tipo === "Fahrenheit to Celsius") {
      return ((temp - 32) * 5) / 9;
    } else {
      return (temp * 9) / 5 + 32;
    }
  };

  const actualizar = async () => {
    const resultado = convertir();

    await actualizarConversion(id, {
      temperatura_original: parseFloat(temp),
      resultado: resultado,
      tipo: tipo,
    });

    navigate("/");
  };

  return (
    <div>
      <h2>Editar Conversión</h2>
      <input
        type="number"
        value={temp}
        onChange={(e) => setTemp(e.target.value)}
      />

      <select value={tipo} onChange={(e) => setTipo(e.target.value)}>
        <option>Fahrenheit to Celsius</option>
        <option>Celsius to Fahrenheit</option>
      </select>

      <button onClick={actualizar}>Actualizar</button>
    </div>
  );
}