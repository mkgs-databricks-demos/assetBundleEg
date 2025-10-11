from typing import Optional

# Methods:

def miles_to_kilometers(miles: float) -> float:
	"""
	Converts miles to kilometers.

	Args:
		miles (float): The distance in miles.

	Returns:
		float: The distance in kilometers.
	"""
	# Multiply miles by the conversion factor to get kilometers
	return miles * 1.60934


#########################################################################

# Classes:

class Animal:
	"""Represents an animal with a name, species, and optional age.
	
	Attributes:
		name (str): The name of the animal.
		species (str): The species of the animal.
		age (Optional[int]): The age of the animal, or None if unknown.
	"""

	def __init__(self, name: str, species: str, age: Optional[int] = None):
		"""
		Initializes an Animal instance with name, species, and optional age.
		
		Args:
			name (str): The name of the animal.
			species (str): The species of the animal.
			age (Optional[int], optional): The age of the animal. Defaults to None.
		"""
		self.name = name
		self.species = species
		self.age = age

	@property
	def name(self) -> str:
		"""Gets the animal's name."""
		return self._name

	@name.setter
	def name(self, value: str):
		"""Sets the animal's name, ensuring it is not empty."""
		if not value:
			raise ValueError("Name cannot be empty.")
		self._name = value

	@property
	def species(self) -> str:
		"""Gets the animal's species."""
		return self._species

	@species.setter
	def species(self, value: str):
		"""Sets the animal's species, ensuring it is not empty."""
		if not value:
			raise ValueError("Species cannot be empty.")
		self._species = value

	@property
	def age(self) -> Optional[int]:
		"""Gets the animal's age."""
		return self._age

	@age.setter
	def age(self, value: Optional[int]):
		"""Sets the animal's age, ensuring it is a non-negative integer or None."""
		if value is not None and (value < 0 or not isinstance(value, int)):
			raise ValueError("Age must be a non-negative integer or None.")
		self._age = value

	def speak(self) -> str:
		"""
		Returns a string representing the animal making a generic sound.
		
		Returns:
			str: A string indicating the animal makes a sound.
		"""
		return f"{self.name} makes a sound."

	def __str__(self) -> str:
		"""
		Returns a string representation of the Animal instance.
		
		Returns:
			str: A formatted string with the animal's details.
		"""
		age_str = f", Age: {self.age}" if self.age is not None else ""
		return f"Animal(Name: {self.name}, Species: {self.species}{age_str})"

	def __eq__(self, other):
		"""
		Checks equality with another Animal instance.
		
		Args:
			other (Animal): Another Animal instance to compare.
		
		Returns:
			bool: True if all attributes are equal, False otherwise.
		"""
		if not isinstance(other, Animal):
			return NotImplemented
		return (self.name, self.species, self.age) == (other.name, other.species, other.age)