import React, { useRef, useState, useEffect } from 'react';
import './EmployeeMultiSelect.css';

const EmployeeMultiSelect = ({ employees, value, onChange, placeholder = 'Выберите сотрудников' }) => {
  const [open, setOpen] = useState(false);
  const ref = useRef();

  useEffect(() => {
    const handleClickOutside = (event) => {
      if (ref.current && !ref.current.contains(event.target)) {
        setOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleToggle = () => setOpen((o) => !o);

  const handleSelect = (id) => {
    if (value.includes(id)) {
      onChange(value.filter((v) => v !== id));
    } else {
      onChange([...value, id]);
    }
  };

  const handleRemoveTag = (id) => {
    onChange(value.filter((v) => v !== id));
  };

  return (
    <div className="employee-multiselect" ref={ref}>
      <div className="selected-tags" onClick={handleToggle} tabIndex={0}>
        {value.length === 0 && <span className="placeholder">{placeholder}</span>}
        {value.map((id) => {
          const emp = employees.find((e) => e.id === id);
          return (
            <span className="tag" key={id}>
              {emp ? emp.full_name : id}
              <button type="button" className="remove-tag" onClick={e => { e.stopPropagation(); handleRemoveTag(id); }}>&times;</button>
            </span>
          );
        })}
        <span className="arrow">▼</span>
      </div>
      {open && (
        <div className="dropdown">
          {employees.map(emp => (
            <label key={emp.id} className="dropdown-item">
              <input
                type="checkbox"
                checked={value.includes(emp.id)}
                onChange={() => handleSelect(emp.id)}
              />
              {emp.full_name}
            </label>
          ))}
        </div>
      )}
    </div>
  );
};

export default EmployeeMultiSelect; 