import React, { useState, useEffect } from "react";

function ProductForm({
  onSubmit,
  initialData,
  loading,
  editId,
  onCancel,
  message,
  error,
}) {
  const [form, setForm] = useState({
    id: "",
    name: "",
    description: "",
    price: "",
    quantity: "",
  });

  // Reset form when initialData changes
  useEffect(() => {
    if (initialData) {
      setForm(initialData);
    } else {
      setForm({
        id: "",
        name: "",
        description: "",
        price: "",
        quantity: "",
      });
    }
  }, [initialData]);

  // Reset form after successful submit
  useEffect(() => {
    if (
      message === "Product created successfully" ||
      message === "Product updated successfully"
    ) {
      setForm({
        id: "",
        name: "",
        description: "",
        price: "",
        quantity: "",
      });
    }
  }, [message]);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    // Simple validation
    if (
      !form.name.trim() ||
      Number(form.price) <= 0 ||
      Number(form.quantity) < 0
    ) {
      alert("Please enter valid product details.");
      return;
    }
    onSubmit(form);
  };

  return (
    <div className="card form-card">
      <h2>{editId ? "Edit Product" : "Add Product"}</h2>
      <form onSubmit={handleSubmit} className="product-form">
        <input
          type="number"
          name="id"
          placeholder="ID"
          value={form.id}
          onChange={handleChange}
          required
          disabled={!!editId}
        />
        <input
          type="text"
          name="name"
          placeholder="Name"
          value={form.name}
          onChange={handleChange}
          required
        />
        <input
          type="text"
          name="description"
          placeholder="Description"
          value={form.description}
          onChange={handleChange}
          required
        />
        <input
          type="number"
          name="price"
          placeholder="Price"
          value={form.price}
          onChange={handleChange}
          required
          step="0.01"
        />
        <input
          type="number"
          name="quantity"
          placeholder="Quantity"
          value={form.quantity}
          onChange={handleChange}
          required
        />
        <div className="form-actions">
          <button className="btn" type="submit" disabled={loading}>
            {editId ? "Update" : "Add"}
          </button>
          {editId && (
            <button
              className="btn btn-secondary"
              type="button"
              onClick={onCancel}
            >
              Cancel
            </button>
          )}
        </div>
      </form>
      {message && <div className="success-msg">{message}</div>}
      {error && <div className="error-msg">{error}</div>}
    </div>
  );
}

export default ProductForm;
