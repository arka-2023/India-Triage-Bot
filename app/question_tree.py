TRIAGE_TREE = {

    "chest pain": {
        "question": "Are you experiencing severe chest pain?",
        "yes": {
            "question": "Are you having difficulty breathing?",
            "yes": {
                "question": "Are you experiencing excessive sweating?",
                "yes": "Emergency",
                "no": "Emergency"
            },
            "no": {
                "question": "Has the chest pain lasted more than 30 minutes?",
                "yes": "Cardiology",
                "no": "General Medicine"
            }
        },
        "no": {
            "question": "Does the pain increase during physical activity?",
            "yes": "Cardiology",
            "no": "General Medicine"
        }
    },

    "cough": {
        "question": "Do you have difficulty breathing?",
        "yes": "Pulmonology",
        "no": "General Medicine"
    },

    "headache": {
        "question": "Are you experiencing dizziness?",
        "yes": "Neurology",
        "no": "General Medicine"
    },
    "fever": {
        "question": "Has the fever lasted more than 3 days?",
        "yes": {
            "question": "Is the temperature above 39°C?",
            "yes": "General Medicine",
            "no": "General Medicine"
        },
        "no": {
            "question": "Do you have body aches?",
            "yes": "General Medicine",
            "no": "General Medicine"
        }
    },
    "shortness of breath": {
        "question": "Are you experiencing breathlessness at rest?",
        "yes": {
            "question": "Are your lips turning blue?",
            "yes": "Emergency",
            "no": "Pulmonology"
        },
        "no": {
            "question": "Do you wheeze?",
            "yes": "Pulmonology",
            "no": "General Medicine"
        }
    },
    "abdominal pain": {
        "question": "Is the pain severe?",
        "yes": {
            "question": "Is there vomiting?",
            "yes": "Gastroenterology",
            "no": "General Surgery"
        },
        "no": {
            "question": "Has the pain lasted more than 24 hours?",
            "yes": "Gastroenterology",
            "no": "General Medicine"
        }
    }
}
