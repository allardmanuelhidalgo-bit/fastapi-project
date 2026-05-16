import { useState } from "react";
import { crearConversion } from "../api/temperatura";
import { useNavigate } from "react-router-dom";

export default function NuevaConversion() {
  const [temp, setTemp] = useState("");
  const [tipo, setTipo] = useState("Fahrenheit to Celsius");
  const navigate = useNavigate();

  const convertir = () => {
    if (tipo === "Fahrenheit to Celsius") {
      return ((temp - 32) * 5) / 9;
    } else {
      return (temp * 9) / 5 + 32;
    }
  };

  const guardar = async () => {
    const resultado = convertir();

    await crearConversion({
      temperatura_original: parseFloat(temp),
      resultado: resultado,
      tipo: tipo,
    });

    navigate("/");
  };

  return (
    <div>
      <h2>Nueva Conversión</h2>
      <input
        type="number"
        placeholder="Temperatura"
        value={temp}
        onChange={(e) => setTemp(e.target.value)}
      />

      <select value={tipo} onChange={(e) => setTipo(e.target.value)}>
        <option>Fahrenheit to Celsius</option>
        <option>Celsius to Fahrenheit</option>
      </select>

      <button onClick={guardar}>Guardar</button>
    </div>
  );
}