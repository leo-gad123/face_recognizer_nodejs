const express = require("express");
const cors = require("cors");
const multer = require("multer");
const { spawn } = require("child_process");
const path = require("path");
const fs = require("fs");

const app = express();
const upload = multer({ dest: "uploads/" });

app.use(cors());
app.use(express.json());

// Recognize face endpoint
app.post("/recognize", upload.single("image"), (req, res) => {
    if (!req.file) {
        return res.json({ name: "No image provided", class: "" });
    }

    const imagePath = req.file.path;
    const python = spawn("python", ["recognize.py", imagePath]);

    let output = "";
    let errorOutput = "";

    python.stdout.on("data", (data) => {
        output += data.toString();
    });

    python.stderr.on("data", (data) => {
        errorOutput += data.toString();
    });

    python.on("close", (code) => {
        // Clean up uploaded file
        fs.unlink(imagePath, (err) => {
            if (err) console.error("Error deleting file:", err);
        });

        if (code !== 0) {
            return res.json({ name: "Error", class: "", error: errorOutput });
        }

        try {
            const result = JSON.parse(output);
            res.json(result);
        } catch (e) {
            res.json({ name: "Parse error", class: "" });
        }
    });
});

// Add student endpoint
app.post("/add-student", upload.single("image"), (req, res) => {
    if (!req.file) {
        return res.json({ status: "no_image" });
    }

    const imagePath = req.file.path;
    const name = req.body.name || "Unknown";
    const className = req.body.className || "CSA";

    const python = spawn("python", ["add_student.py", imagePath, name, className]);

    let output = "";
    let errorOutput = "";

    python.stdout.on("data", (data) => {
        output += data.toString();
    });

    python.stderr.on("data", (data) => {
        errorOutput += data.toString();
    });

    python.on("close", (code) => {
        // Clean up uploaded file
        fs.unlink(imagePath, (err) => {
            if (err) console.error("Error deleting file:", err);
        });

        if (code !== 0) {
            return res.json({ status: "error", error: errorOutput });
        }

        try {
            const result = JSON.parse(output);
            res.json(result);
        } catch (e) {
            res.json({ status: "success" });
        }
    });
});

const PORT = 5000;
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
