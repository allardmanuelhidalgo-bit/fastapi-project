import { BrowserRouter, Routes, Route } from "react-router-dom";
import ListaConversiones from "./pages/ListaConversiones";
import NuevaConversion from "./pages/NuevaConversion";
import EditarConversion from "./pages/EditarConversion";
import "./App.css";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<ListaConversiones />} />
        <Route path="/nueva" element={<NuevaConversion />} />
        <Route path="/editar/:id" element={<EditarConversion />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;