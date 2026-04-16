CREATE DATABASE IF NOT EXISTS Recipe_generator;
USE Recipe_generator;

CREATE TABLE IF NOT EXISTS Users (
    User_id INT PRIMARY KEY AUTO_INCREMENT,
    Username VARCHAR(50) UNIQUE NOT NULL,
    Password_hash VARCHAR(255) NOT NULL,
    Created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS Ingredients (
    Ingredient_id INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100) UNIQUE NOT NULL,
    Food_category VARCHAR(50),
    Created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS Recipes (
    Recipe_id INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(150) NOT NULL,
    Cuisine VARCHAR(50),
    Instructions TEXT NOT NULL,
    Ingredient_summary TEXT,
    Created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS RecipeIngredients (
    Recipe_id INT NOT NULL,
    Ingredient_id INT NOT NULL,
    Quantity VARCHAR(50),
    PRIMARY KEY (Recipe_id, Ingredient_id),
    FOREIGN KEY (Recipe_id) REFERENCES Recipes(Recipe_id) ON DELETE CASCADE,
    FOREIGN KEY (Ingredient_id) REFERENCES Ingredients(Ingredient_id) ON DELETE CASCADE
);

CREATE INDEX idx_ingredients_name ON Ingredients (Name);
CREATE INDEX idx_recipes_name ON Recipes (Name);
CREATE INDEX idx_recipes_cuisine ON Recipes (Cuisine);

INSERT INTO Ingredients (Name, Food_category) VALUES
('Tomato', 'Vegetable'),
('Cheese', 'Dairy'),
('Bread', 'Grain'),
('Eggs', 'Protein'),
('Milk', 'Dairy'),
('Onion', 'Vegetable'),
('Garlic', 'Vegetable'),
('Chicken Breast', 'Protein'),
('Rice', 'Grain'),
('Carrot', 'Vegetable'),
('Potato', 'Vegetable'),
('Olive Oil', 'Fat'),
('Salt', 'Seasoning'),
('Pepper', 'Seasoning'),
('Pasta', 'Grain'),
('Butter', 'Fat'),
('Spinach', 'Vegetable'),
('Bell Pepper', 'Vegetable'),
('Beef Mince', 'Protein'),
('Cucumber', 'Vegetable'),
('Lemon', 'Vegetable'),
('Basil', 'Herb'),
('Chili Powder', 'Seasoning'),
('Yogurt', 'Dairy'),
('Fish Fillet', 'Protein'),
('Lentils', 'Protein'),
('Coriander', 'Herb'),
('Honey', 'Sweetener'),
('Oats', 'Grain');

INSERT INTO Recipes (Name, Cuisine, Instructions, Ingredient_summary) VALUES
('Shakshuka', 'Middle Eastern',
'Warm olive oil in a pan over medium heat. Add onion, garlic, and bell pepper until softened. Stir in chopped tomatoes and spices, until the sauce thickens. Crack eggs into the mixture, cover, and cook until set. Top with coriander.',
'Onion (1), Garlic (2 cloves), Bell pepper (1), Tomatoes (2), Eggs (2), Olive oil (1 tbsp), Coriander'),
('Chicken Alfredo Pasta', 'Italian',
'Cook pasta until al dente. In a skillet, add chicken pieces with garlic and butter. Pour in milk and stir in cheese to form a sauce. Combine with pasta and serve as needed.',
'Pasta (100g), Chicken breast (150g), Garlic (2 cloves), Butter (1 tbsp), Milk (100ml), Cheese (50g)'),
('Vegetable Curry', 'Asian',
'Fry onion, garlic, and ginger in oil. Add carrot, potato, and spinach, stir in tomatoes and spices. Simmer until vegetables are soft. Serve with rice.',
'Onion (1), Garlic (2 cloves), Carrot (1), Potato (1), Spinach (1 cup), Tomatoes (2), Chili powder (1 tsp)'),
('Beef Lasagna', 'Italian',
'Brown beef mince with onion and garlic, then add tomatoes to make a sauce. Layer pasta sheets with the beef mince and cheese. Bake until golden.',
'Beef mince (200g), Onion (1), Garlic (2 cloves), Tomatoes (2), Pasta sheets (100g), Cheese (100g)'),
('Grilled Lemon Fish', 'Mediterranean',
'Marinate fish with lemon juice, garlic, salt, and pepper. Grill until cooked through and charred slightly.',
'Fish fillet (150g), Lemon (1), Garlic (2 cloves), Salt (1 tsp), Pepper (1 tsp)'),
('Carrot Lentil Soup', 'General',
'Simmer lentils with carrot, onion, garlic, and spices. Blend until smooth, then drizzle olive oil and top with coriander.',
'Lentils (1 cup), Carrot (1), Onion (1), Garlic (2 cloves), Coriander leaves, Olive oil (1 tbsp)'),
('Greek Salad', 'Mediterranean',
'Dice cucumber, tomato, onion, and bell pepper. Add cheese, olive oil, lemon juice, and basil leaves.',
'Cucumber (1), Tomatoes (2), Onion (1), Bell pepper (1), Cheese (50g), Olive oil (1 tbsp), Lemon (1), Basil leaves'),
('Honey Oat Pancakes', 'General',
'Combine oats, milk, eggs, and honey into a smooth batter. Cook the mixture in butter until golden on both sides. Add a honey drizzle.',
'Oats (50g), Milk (100ml), Eggs (2), Honey (2 tbsp), Butter (1 tbsp)'),
('Chicken Soup', 'General',
'Simmer chicken with onion, carrot, garlic, and potato until tender. Season with salt and pepper. Cook until broth has a rich flavour.',
'Chicken breast (150g), Onion (1), Carrot (1), Garlic (2 cloves), Potato (1), Salt (1 tsp), Pepper (1 tsp)'),
('Spinach & Cheese Quiche', 'French',
'Whisk eggs with milk, then add in spinach and cheese. Pour mixture into a pastry base and bake until golden brown.',
'Eggs (3), Milk (100ml), Spinach (1 cup), Cheese (100g), Butter (1 tbsp)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(1, 6,  'onion (1 medium)'),
(1, 7,  'garlic (2 cloves)'),
(1, 18, 'bell pepper (1)'),
(1, 1,  'tomatoes (2)'),
(1, 4,  'eggs (2)'),
(1, 12, 'olive oil (1 tbsp)'),
(1, 27, 'fresh coriander (handful)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(2, 15, 'pasta (100g)'),
(2, 8,  'chicken breast (150g)'),
(2, 7,  'garlic (2 cloves)'),
(2, 16, 'butter (1 tbsp)'),
(2, 5,  'milk (100ml)'),
(2, 2,  'cheese (50g)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(3, 6,  'onion (1 medium)'),
(3, 7,  'garlic (2 cloves)'),
(3, 10, 'carrot (1)'),
(3, 11, 'potato (1)'),
(3, 17, 'spinach (1 cup)'),
(3, 1,  'tomatoes (2)'),
(3, 23, 'chili powder (1 tsp)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(4, 19, 'beef mince (200g)'),
(4, 6,  'onion (1 medium)'),
(4, 7,  'garlic (2 cloves)'),
(4, 1,  'tomatoes (2)'),
(4, 15, 'pasta sheets (100g)'),
(4, 2,  'cheese (100g)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(5, 25, 'fish fillet (150g)'),
(5, 21, 'lemon (1)'),
(5, 7,  'garlic (2 cloves)'),
(5, 13, 'salt (1 tsp)'),
(5, 14, 'pepper (1 tsp)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(6, 26, 'lentils (1 cup)'),
(6, 10, 'carrot (1)'),
(6, 6,  'onion (1 medium)'),
(6, 7,  'garlic (2 cloves)'),
(6, 27, 'coriander leaves (handful)'),
(6, 12, 'olive oil (1 tbsp)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(7, 20, 'cucumber (1)'),
(7, 1,  'tomatoes (2)'),
(7, 6,  'onion (1 medium)'),
(7, 18, 'bell pepper (1)'),
(7, 2,  'cheese (50g)'),
(7, 12, 'olive oil (1 tbsp)'),
(7, 21, 'lemon juice (from 1 lemon)'),
(7, 22, 'basil leaves (few)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(8, 29, 'oats (50g)'),
(8, 5,  'milk (100ml)'),
(8, 4,  'eggs (2)'),
(8, 28, 'honey (2 tbsp)'),
(8, 16, 'butter (1 tbsp)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(9, 8,  'chicken breast (150g)'),
(9, 6,  'onion (1 medium)'),
(9, 10, 'carrot (1)'),
(9, 7,  'garlic (2 cloves)'),
(9, 11, 'potato (1)'),
(9, 13, 'salt (1 tsp)'),
(9, 14, 'pepper (1 tsp)');

INSERT INTO RecipeIngredients (Recipe_id, Ingredient_id, Quantity) VALUES
(10, 4,  'eggs (3)'),
(10, 5,  'milk (100ml)'),
(10, 17, 'spinach (1 cup)'),
(10, 2,  'cheese (100g)'),
(10, 16, 'butter (1 tbsp)');