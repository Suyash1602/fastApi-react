import React from "react";

const SearchBar = ({ value, onChange }) => (
  <div className="search">
    <input
      type="text"
      placeholder="Search by id, name or description..."
      value={value}
      onChange={onChange}
      aria-label="Search products"
    />
  </div>
);

export default SearchBar;
