import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from calculator import Calculator

class TestCalculator:
    @pytest.fixture
    def calc(self):
        """Фикстура для создания экземпляра калькулятора"""
        return Calculator()

    # Тест 1: Базовые арифметические операции
    def test_basic_operations(self, calc):
        """Тестирование основных математических операций с положительными числами"""
        assert calc.add(5, 3) == 8
        assert calc.subtract(10, 4) == 6
        assert calc.multiply(7, 6) == 42
        assert calc.divide(15, 3) == 5

    # Тест 2: Граничные условия и специальные случаи
    def test_edge_cases(self, calc):
        """Тестирование граничных условий и специальных случаев"""
        # Операции с нулем
        assert calc.add(0, 5) == 5
        assert calc.subtract(5, 0) == 5
        assert calc.multiply(10, 0) == 0
        
        # Отрицательные числа
        assert calc.add(-3, 3) == 0
        assert calc.subtract(5, -3) == 8
        assert calc.multiply(-4, 5) == -20

    # Тест 3: Обработка ошибок при делении
    def test_division_errors(self, calc):
        """Тестирование обработки ошибок при делении на ноль"""
        # Проверка возникновения исключения
        with pytest.raises(ValueError) as exc_info:
            calc.divide(10, 0)
        assert str(exc_info.value) == "Cannot divide by zero"
        
        # Проверка корректного деления после ошибки
        assert calc.divide(10, 2) == 5

    # Тест 4: Вычисление факториала
    def test_factorial(self, calc):
        """Тестирование вычисления факториала"""
        # Базовые случаи
        assert calc.factorial(0) == 1
        assert calc.factorial(1) == 1
        assert calc.factorial(5) == 120
        
        # Обработка ошибок для отрицательных чисел
        with pytest.raises(ValueError) as exc_info:
            calc.factorial(-1)
        assert str(exc_info.value) == "Factorial is not defined for negative numbers"

    # Тест 5: Операции с дробными числами
    def test_float_operations(self, calc):
        """Тестирование операций с числами с плавающей точкой"""
        # Используем approx для сравнения чисел с плавающей точкой
        assert calc.add(2.5, 3.1) == pytest.approx(5.6)
        assert calc.divide(5.5, 2) == pytest.approx(2.75)
        assert calc.multiply(1.5, 2.0) == pytest.approx(3.0)

    # Тест 6: Возведение в степень
    def test_power_operations(self, calc):
        """Тестирование возведения в степень"""
        assert calc.power(2, 3) == 8
        assert calc.power(5, 0) == 1
        assert calc.power(10, 1) == 10
        
        # Проверка ошибок для отрицательных степеней
        with pytest.raises(ValueError) as exc_info:
            calc.power(2, -1)
        assert str(exc_info.value) == "Exponent must be non-negative"

    # Параметризованный тест для сложения
    @pytest.mark.parametrize("a,b,expected", [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (100, 200, 300),
    ])
    def test_add_parameterized(self, calc, a, b, expected):
        """Параметризованный тест для операции сложения"""
        assert calc.add(a, b) == expected

    # Параметризованный тест для умножения
    @pytest.mark.parametrize("a,b,expected", [
        (2, 3, 6),
        (0, 5, 0),
        (-2, 4, -8),
        (10, 1.5, 15),
    ])
    def test_multiply_parameterized(self, calc, a, b, expected):
        """Параметризованный тест для операции умножения"""
        assert calc.multiply(a, b) == pytest.approx(expected)