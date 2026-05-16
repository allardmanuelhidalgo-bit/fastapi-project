import { useEffect, useState } from "react";
import { obtenerConversiones, eliminarConversion } from "../api/temperatura";
import { Link } from "react-router-dom";

export default function ListaConversiones() {
  const [datos, setDatos] = useState([]);

  const cargarDatos = async () => {
    const data = await obtenerConversiones();
    setDatos(data);
  };

  const borrar = async (id) => {
    await eliminarConversion(id);
    cargarDatos();
  };

  useEffect(() => {
    cargarDatos();
  }, []);

  return (
    <div>
      <h2>Lista de Conversiones</h2>
      <Link to="/nueva">Nueva Conversión</Link>
      <table border="1">
        <thead>
          <tr>
            <th>ID</th>
            <th>Temperatura</th>
            <th>Resultado</th>
            <th>Tipo</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          {datos.map((item) => (
            <tr key={item.id}>
              <td>{item.id}</td>
              <td>{item.temperatura_original}</td>
              <td>{item.resultado}</td>
              <td>{item.tipo}</td>
              <td>
                <Link to={`/editar/${item.id}`}>Editar</Link>{" "}
                <button onClick={() => borrar(item.id)}>Eliminar</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}