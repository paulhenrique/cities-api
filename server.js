const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const PORT = process.env.PORT || 3500;

// Pasta onde estão os arquivos JSON
const citiesDir = path.join(__dirname, "cities");

// Retorna lista de estados disponíveis
app.get("/cities", (req, res) => {
  const files = fs.readdirSync(citiesDir).filter((f) => f.endsWith(".json"));
  const states = files.map((f) =>
    f.replace("cidades_", "").replace(".json", "")
  );
  res.json({ estados: states });
});

// Retorna cidades de um estado específico
app.get("/cities/:uf", (req, res) => {
  const uf = req.params.uf.toUpperCase();
  const filePath = path.join(citiesDir, `cidades_${uf}.json`);

  if (!fs.existsSync(filePath)) {
    return res.status(404).json({ erro: "Estado não encontrado" });
  }

  const data = JSON.parse(fs.readFileSync(filePath, "utf-8"));
  res.json(data);
});

// Retorna todas as cidades do Brasil
app.get("/cities/all", (req, res) => {
  const files = fs.readdirSync(citiesDir).filter((f) => f.endsWith(".json"));
  let allCities = [];

  files.forEach((file) => {
    const data = JSON.parse(
      fs.readFileSync(path.join(citiesDir, file), "utf-8")
    );
    allCities = allCities.concat(data);
  });

  res.json(allCities);
});

// Inicia servidor
app.listen(PORT, () => {
  console.log(`✅ Servidor rodando em http://localhost:${PORT}`);
});
