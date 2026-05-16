import axios from "axios";

const API = "http://127.0.0.1:8000/api/conversiones/temperatura";

export const obtenerConversiones = async () => {
  const res = await axios.get(API);
  return res.data;
};

export const obtenerConversion = async (id) => {
  const res = await axios.get(`${API}/${id}`);
  return res.data;
};

export const crearConversion = async (data) => {
  const res = await axios.post(API, data);
  return res.data;
};

export const actualizarConversion = async (id, data) => {
  const res = await axios.put(`${API}/${id}`, data);
  return res.data;
};

export const eliminarConversion = async (id) => {
  await axios.delete(`${API}/${id}`);
};