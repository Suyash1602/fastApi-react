import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8000",
});

export const fetchProducts = () => api.get("/products/");
export const fetchProduct = (id) => api.get(`/products/${id}`);
export const createProduct = (data) => api.post("/products/", data);
export const updateProduct = (id, data) => api.put(`/products/${id}`, data);
export const deleteProduct = (id) => api.delete(`/products/${id}`);
