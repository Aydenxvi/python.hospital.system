class Doctor:
    """Класс для представления информации о враче."""
    def __init__(self, name: str, specialty: str):
        self.name = name
        self.specialty = specialty


class Patient:
    """Класс для представления информации о пациенте."""
    def __init__(self, name: str, passport: str, age: int, phone: str):
        self.name = name
        self.passport = passport
        self.age = age
        self.phone = phone
        self.assigned_doctor = "Не назначен"


def get_safe_int(prompt: str, min_val: int = None, max_val: int = None) -> int:
    """Вспомогательная функция для безопасного ввода целых чисел."""
    while True:
        try:
            val = int(input(prompt))
            if min_val is not None and val < min_val:
                print(f"Число должно быть не меньше {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"Число должно быть не больше {max_val}.")
                continue
            return val
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите целое число.")


def main():
    # Предзаполненный список доступных докторов
    doctors = [
        Doctor("Иванов Иван Иванович", "Кардиолог"),
        Doctor("Петрова Ольга Васильевна", "Невролог"),
        Doctor("Сидоров Алексей Петрович", "Хирург"),
        Doctor("Смирнова Анна Сергеевна", "Педиатр")
    ]

    # Список для хранения пациентов (динамический аналог массива в Python)
    patients = []

    while True:
        print("\n===== МЕНЮ УПРАВЛЕНИЯ БОЛЬНИЦЕЙ =====")
        print("1. Регистрация нового пациента")
        print("2. Просмотр списка доступных докторов")
        print("3. Назначение доктора для пациента")
        print("4. Вывод полной базы данных пациентов")
        print("5. Выход из программы")
        
        choice = get_safe_int("Выберите пункт меню: ", min_val=1, max_val=5)

        if choice == 1:
            # Регистрация нового пациента
            print("\n--- Регистрация нового пациента ---")
            name = input("Введите ФИО пациента: ").strip()
            passport = input("Введите номер паспорта: ").strip()
            age = get_safe_int("Введите возраст пациента: ", min_val=1)
            phone = input("Введите контактный телефон: ").strip()

            new_patient = Patient(name, passport, age, phone)
            patients.append(new_patient)
            print("Пациент успешно зарегистрирован в базе данных.")

        elif choice == 2:
            # Просмотр списка докторов
            print("\n--- Список доступных специалистов ---")
            for i, doc in enumerate(doctors, 1):
                print(f"{i}. Врач: {doc.name} | Специальность: {doc.specialty}")

        elif choice == 3:
            # Назначение врача
            if not patients:
                print("База данных пациентов пуста. Сначала зарегистрируйте пациента.")
                continue

            search_passport = input("Введите номер паспорта пациента для поиска: ").strip()
            
            # Поиск пациента по паспорту
            patient = None
            for p in patients:
                if p.passport == search_passport:
                    patient = p
                    break

            if patient is None:
                print("Пациент с указанным номером паспорта не найден.")
            else:
                print(f"Пациент найден: {patient.name}")
                print(f"Текущий лечащий врач: {patient.assigned_doctor}\n")

                print("Выберите врача для назначения:")
                for i, doc in enumerate(doctors, 1):
                    print(f"{i}. {doc.name} ({doc.specialty})")
                
                doc_choice = get_safe_int(
                    f"Введите номер врача (1-{len(doctors)}): ", 
                    min_val=1, 
                    max_val=len(doctors)
                )

                selected_doctor = doctors[doc_choice - 1]
                patient.assigned_doctor = selected_doctor.name
                print(f"Врач {selected_doctor.name} успешно назначен пациенту {patient.name}.")

        elif choice == 4:
            # Вывод базы данных пациентов
            if not patients:
                print("База данных зарегистрированных пациентов пуста.")
            else:
                print(f"\n--- База данных пациентов (Всего: {len(patients)}) ---")
                for i, p in enumerate(patients, 1):
                    print(f"Пациент №{i}")
                    print(f"  ФИО:          {p.name}")
                    print(f"  Паспорт:      {p.passport}")
                    print(f"  Возраст:      {p.age}")
                    print(f"  Телефон:      {p.phone}")
                    print(f"  Лечащий врач: {p.assigned_doctor}")
                    print("-" * 40)

        elif choice == 5:
            # Выход из программы
            print("Выход из системы. Программа завершена.")
            break


if __name__ == "__main__":
    main()