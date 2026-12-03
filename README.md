# Ex.05 Complex Problem: Restaurant Website
## Date:01-12-26

## AIM:
To develop a static Restaurant website to display the food items and services provided by them.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in Localhost.

## PROGRAM:
```html
{% load static %}
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="Discover the menu, book a table, and visit Juicy Orange.">
    <title>Juicy Orange | Chicago</title>
    <link rel="stylesheet" href="{% static 'myapp/styles.css' %}">
</head>
<body>
    <div class="page-shell">
        <header class="site-header">
            <a class="brand" href="#home" aria-label="Juicy Orange home">
                <svg class="brand-mark" viewBox="0 0 80 80" role="img" aria-label="Juicy Orange logo">
                    <circle cx="40" cy="45" r="29" fill="currentColor"/>
                    <path d="M39 17c3-10 13-14 23-11-3 10-12 15-23 13" fill="currentColor"/>
                    <path d="M40 17c7-5 13-8 20-10" fill="none" stroke="#fff4e8" stroke-linecap="round" stroke-width="2.5"/>
                    <path d="M40 17v-5" fill="none" stroke="#fff4e8" stroke-linecap="round" stroke-width="2.5"/>
                </svg>
                <span>Juicy Orange</span>
            </a>
        </header>

        <nav class="main-nav" aria-label="Main navigation">
            <a href="#home">Home</a>
            <a href="#menu">Menu</a>
            <a href="{% url 'admin:index' %}">Administration</a>
            <a href="#contact">Contact Us</a>
        </nav>

        <main id="home">
            <section class="promotion" aria-labelledby="promotion-title">
                <div class="promotion-content">
                    <h1 id="promotion-title">30% Off This Weekend</h1>
                    <p>Celebrate the weekend with fresh pasta and Mediterranean favorites at Juicy Orange. Enjoy seasonal ingredients, warm hospitality, and something delicious for everyone.</p>
                </div>
            </section>

            <section class="feature-grid" aria-label="Restaurant highlights">
                <article class="feature-card" id="menu">
                    <h2>Our New Menu</h2>
                    <img src="https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&amp;fit=crop&amp;w=900&amp;q=85" alt="Fresh Mediterranean food prepared with seasonal ingredients" loading="lazy">
                    <p>Try our newest Mediterranean dishes, made with seasonal ingredients and the bright, bold flavors Juicy Orange is known for.</p>
                    <a href="#contact">See our new menu</a>
                </article>

                <article class="feature-card">
                    <h2>Book a table</h2>
                    <img src="https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&amp;fit=crop&amp;w=900&amp;q=85" alt="A table set for a restaurant meal" loading="lazy">
                    <p>Make time for a meal worth sharing. Reserve a table for your next lunch, dinner, or special occasion.</p>
                    <a href="#contact">Book your table now</a>
                </article>

                <article class="feature-card" id="about">
                    <h2>Opening Hours</h2>
                    <img src="https://images.unsplash.com/photo-1556911220-bff31c812dba?auto=format&amp;fit=crop&amp;w=900&amp;q=85" alt="Chef preparing ingredients in a kitchen" loading="lazy">
                    <p>Join us for a relaxed meal, prepared fresh by our kitchen team.</p>
                    <ul class="hours">
                        <li>Mon - Fri: 2pm - 10pm</li>
                        <li>Sat: 2pm - 11pm</li>
                        <li>Sun: 2pm - 9pm</li>
                    </ul>
                </article>
            </section>
        </main>

        <footer class="site-footer" id="contact">
            <a class="footer-mark" href="#home" aria-label="Back to Juicy Orange home">
                <svg viewBox="0 0 80 80" aria-hidden="true">
                    <circle cx="40" cy="45" r="29" fill="currentColor"/>
                    <path d="M39 17c3-10 13-14 23-11-3 10-12 15-23 13" fill="currentColor"/>
                    <path d="M40 17c7-5 13-8 20-10" fill="none" stroke="#fff4e8" stroke-linecap="round" stroke-width="2.5"/>
                    <path d="M40 17v-5" fill="none" stroke="#fff4e8" stroke-linecap="round" stroke-width="2.5"/>
                </svg>
            </a>
            <div class="footer-rule"></div>
            <p class="credit">Designed and Developed by <span>Rohith Krishna K -26010888</span></p>
        </footer>
    </div>
</body>
</html>
```


## OUTPUT:
![alt text](image-1.png)


## RESULT:
The program for designing static Restaurant website using HTML and CSS is completed successfully.
