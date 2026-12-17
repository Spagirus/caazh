PRAGMA foreign_keys = ON;

CREATE TABLE houses (
    id CHAR(32) PRIMARY KEY NOT NULL,
    name VARCHAR(255) NOT NULL,
    address VARCHAR(230) NOT NULL UNIQUE,
    created_at DATETIME NOT NULL
);

CREATE TABLE flats (
    id CHAR(32) PRIMARY KEY NOT NULL,
    house_id CHAR(32) NOT NULL,
    grade VARCHAR(2) NOT NULL,
    floor INTEGER NOT NULL,
    number INTEGER NOT NULL,
    FOREIGN KEY (house_id) REFERENCES houses (id) ON DELETE CASCADE,
    UNIQUE (house_id, number),
    CHECK (grade IN ('ms', 'c', 'vs', 'gs')),
    CHECK (floor BETWEEN 1 AND 5),
    CHECK (
        (grade = 'ms' AND floor IN (1, 2))
        OR (grade = 'c' AND floor IN (2, 3))
        OR (grade = 'vs' AND floor = 4)
        OR (grade = 'gs' AND floor = 5)
    ),
    CHECK (number BETWEEN floor * 100 + 1 AND floor * 100 + 99)
);

CREATE TABLE places (
    id CHAR(32) PRIMARY KEY NOT NULL,
    flat_id CHAR(32) NOT NULL,
    user_uuid CHAR(32) NULL UNIQUE,
    place_num INTEGER NOT NULL,
    settled_at DATETIME NULL,
    FOREIGN KEY (flat_id) REFERENCES flats (id) ON DELETE CASCADE,
    UNIQUE (flat_id, place_num),
    CHECK (place_num >= 1)
);
