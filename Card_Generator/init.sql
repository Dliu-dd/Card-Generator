CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL, 
    description TEXT
);

INSERT INTO users (username, email, password, description) VALUES ('admin', 'adm1n@admin.com', '6f226991dc6abc9b6740bad66ce6c977f7f6f069b82686088ee20ee8af3a9e7169c63d40e2d11f23f93f745f1e2106041cf72eaa1e465eaf4182ed06b55f7b80', '>_<');