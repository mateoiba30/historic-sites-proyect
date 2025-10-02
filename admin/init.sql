-- Este script se ejecuta solo la primera vez
CREATE DATABASE "proyecto-db";

-- Conectar a la base de datos y habilitar PostGIS
\c "proyecto-db";

-- Habilitar la extensión PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;