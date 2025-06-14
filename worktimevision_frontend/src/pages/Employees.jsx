import React, { useState, useEffect } from 'react';
import { 
  getEmployees, 
  createEmployee, 
  updateEmployee, 
  deleteEmployee 
} from '../api/employees';
// import Layout from '../components/common/Layout';
import Button from '../components/common/Button';
import EmployeeForm from '../components/settings/EmployeeForm';

const Employees = ({title}) => {
  const [employees, setEmployees] = useState([]);
  const [showForm, setShowForm] = useState(false);
  const [currentEmployee, setCurrentEmployee] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  // Загрузка списка сотрудников
  const fetchEmployees = async () => {
    setIsLoading(true);
    try {
      const data = await getEmployees();
      setEmployees(data);
      setError(null);
    } catch (err) {
      console.error('Ошибка загрузки сотрудников:', err);
      setError('Не удалось загрузить список сотрудников');
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    fetchEmployees();
  }, []);

  // Обработка создания/обновления сотрудника
  const handleSubmitEmployee = async (employeeData) => {
    try {
      setIsLoading(true);
      let updatedEmployees;
      
      if (currentEmployee) {
        // Редактирование существующего сотрудника
        const updatedEmployee = await updateEmployee(currentEmployee.id, employeeData);
        updatedEmployees = employees.map(emp => 
          emp.id === currentEmployee.id ? updatedEmployee : emp
        );
      } else {
        // Создание нового сотрудника
        const newEmployee = await createEmployee(employeeData);
        updatedEmployees = [...employees, newEmployee];
      }
      
      setEmployees(updatedEmployees);
      setShowForm(false);
      setCurrentEmployee(null);
      setError(null);
      return true;
    } catch (err) {
      console.error('Ошибка сохранения сотрудника:', err);
      setError(`Не удалось ${currentEmployee ? 'обновить' : 'создать'} сотрудника`);
      return false;
    } finally {
      setIsLoading(false);
    }
  };

  // Удаление сотрудника
  const handleDeleteEmployee = async (id) => {
    if (!window.confirm('Вы уверены, что хотите удалить сотрудника?')) return;
    
    try {
      setIsLoading(true);
      await deleteEmployee(id);
      setEmployees(employees.filter(employee => employee.id !== id));
      setError(null);
    } catch (err) {
      console.error('Ошибка удаления сотрудника:', err);
      setError('Не удалось удалить сотрудника');
    } finally {
      setIsLoading(false);
    }
  };

  // Открытие формы для редактирования
  const handleEditEmployee = (employee) => {
    setCurrentEmployee(employee);
    setShowForm(true);
  };

  // Открытие формы для создания
  const handleAddEmployee = () => {
    setCurrentEmployee(null);
    setShowForm(true);
  };

  return (
    <>
      <div className="section-header">
        <h2>Список сотрудников</h2>
        <Button 
          variant="primary" 
          onClick={handleAddEmployee}
          disabled={isLoading}
        >
          Добавить сотрудника
        </Button>
      </div>

      {error && <div className="error-message">{error}</div>}

      {showForm && (
        <EmployeeForm 
          onClose={() => {
            setShowForm(false);
            setCurrentEmployee(null);
          }}
          onSubmit={handleSubmitEmployee}
          initialData={currentEmployee}
        />
      )}

      {isLoading && !showForm ? (
        <div>Загрузка данных...</div>
      ) : employees.length === 0 ? (
        <p>Нет сотрудников</p>
      ) : (
        <table className="employees-table">
          <thead>
            <tr>
              <th>Имя</th>
              <th>Отдел</th>
              <th>Должность</th>
              <th>Статус</th>
              <th>Действия</th>
            </tr>
          </thead>
          <tbody>
            {employees.map(employee => (
              <tr key={employee.id}>
                <td>{employee.full_name}</td>
                <td>{employee.department}</td>
                <td>{employee.position || '-'}</td>
                <td>{employee.is_active ? 'Активен' : 'Неактивен'}</td>
                <td>
                  <Button 
                    variant="secondary" 
                    size="small"
                    onClick={() => handleEditEmployee(employee)}
                    disabled={isLoading}
                  >
                    Редактировать
                  </Button>
                  <Button 
                    variant="danger" 
                    size="small"
                    onClick={() => handleDeleteEmployee(employee.id)}
                    disabled={isLoading}
                  >
                    Удалить
                  </Button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </>
  );
};

export default Employees;