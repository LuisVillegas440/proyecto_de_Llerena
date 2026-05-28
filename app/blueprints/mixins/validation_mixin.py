# Validation and utility mixins
import json

class PromedioMixin:
    def calcular_promedio(self, notas):
        return sum(notas) / len(notas)
    
class ValidationMixin:
    def validate_email(self, correo):
        return "@" in correo and "." in correo
    def validate_age(self, age):
        return age >= 18
    
class NameValidationMixin:

    @staticmethod
    def validate_name(name):

        # Remove extra spaces at the beginning and end
        name = name.strip()

        # Validate empty spaces
        if not name:
            raise ValueError("The name cannot be empty.")

        # Validate only letters and spaces
        if not all(part.isalpha() for part in name.split()):
            raise ValueError("The name must contain only letters.")

        # Format name correctly
        formatted_name = " ".join(word.capitalize() for word in name.split())

        return formatted_name
    
class AgeValidationMixin:
    @staticmethod
    def validate_age(age):
        if not isinstance(age, int):
            raise ValueError("Age must be an integer")
        
        if age <= 0:
            raise ValueError("Age must be greater than 0")
        
        if age > 120:
            raise ValueError("Invalid age")
        
        return age

class ExportMixin:
    def export_json(self, data):
        return json.dumps(data, indent=4)

    def export_csv(self, data):
        csv_data = ""

        headers = data[0].keys()

        # Encabezados alineados
        csv_data += f"{'NAME':<15}{'PRICE':<10}{'STOCK':<10}\n"
        csv_data += "-" * 35 + "\n"

        for row in data:

            csv_data += (
                f"{row['name']:<15}"
                f"{row['price']:<10}"
                f"{row['stock']:<10}\n"
            )

        return csv_data