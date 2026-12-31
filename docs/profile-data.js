const CAREER_TEMPLATE = {
  "schema_version": 1,
  "profile_label": null,
  "background": {
    "industries": [],
    "education": [],
    "experience": [],
    "skills": [],
    "career_stage": null
  },
  "targets": {
    "industries": [],
    "roles": [],
    "employers": [],
    "locations": [],
    "employment_types": [],
    "work_arrangements": [],
    "seniority": [],
    "excluded_roles": [],
    "excluded_industries": []
  },
  "preferences": {
    "salary": {
      "currency": null,
      "period": null,
      "basis": null,
      "min": null,
      "max": null,
      "minimum_is_hard": false
    },
    "commute_max_minutes": null,
    "travel": null,
    "schedule": null,
    "employer_types": [],
    "languages": [],
    "custom": []
  },
  "learning": {
    "weekly_hours": null,
    "budget": null,
    "budget_currency": null,
    "horizon": null,
    "preferred_languages": []
  },
  "scoring": {
    "fit_weights": {
      "domain_experience": 20,
      "role_responsibilities": 30,
      "technical_skills": 25,
      "education_credentials": 10,
      "transferable_skills": 15
    },
    "preference_weights": {
      "compensation": 20,
      "career_growth": 25,
      "role_interest": 20,
      "work_life": 15,
      "employer": 10,
      "location": 10
    }
  },
  "enabled_modules": [
    "career-job-search",
    "career-job-matching",
    "career-company-research",
    "career-skill-gap",
    "career-cv-interview",
    "career-roadmap"
  ]
};
const CAREER_SCHEMA = {
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Career Skills Private Profile",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "profile_label",
    "background",
    "targets",
    "preferences",
    "learning",
    "scoring",
    "enabled_modules"
  ],
  "properties": {
    "schema_version": {
      "const": 1
    },
    "profile_label": {
      "type": [
        "string",
        "null"
      ],
      "minLength": 1
    },
    "background": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "industries",
        "education",
        "experience",
        "skills",
        "career_stage"
      ],
      "properties": {
        "industries": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "education": {
          "type": "array",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "id",
              "description",
              "evidence_status"
            ],
            "properties": {
              "id": {
                "type": "string",
                "pattern": "^[a-zA-Z][a-zA-Z0-9_-]*$"
              },
              "description": {
                "type": "string",
                "minLength": 1
              },
              "evidence_status": {
                "enum": [
                  "user_confirmed",
                  "self_assessed",
                  "estimated",
                  "unknown"
                ]
              }
            }
          }
        },
        "experience": {
          "type": "array",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "id",
              "description",
              "evidence_status"
            ],
            "properties": {
              "id": {
                "type": "string",
                "pattern": "^[a-zA-Z][a-zA-Z0-9_-]*$"
              },
              "description": {
                "type": "string",
                "minLength": 1
              },
              "evidence_status": {
                "enum": [
                  "user_confirmed",
                  "self_assessed",
                  "estimated",
                  "unknown"
                ]
              }
            }
          }
        },
        "skills": {
          "type": "array",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "id",
              "name",
              "level",
              "evidence_status",
              "evidence_ids"
            ],
            "properties": {
              "id": {
                "type": "string",
                "pattern": "^[a-zA-Z][a-zA-Z0-9_-]*$"
              },
              "name": {
                "type": "string",
                "minLength": 1
              },
              "level": {
                "enum": [
                  "L0",
                  "L1",
                  "L2",
                  "L3",
                  "L4",
                  "L5",
                  null
                ]
              },
              "evidence_status": {
                "enum": [
                  "user_confirmed",
                  "self_assessed",
                  "estimated",
                  "unknown"
                ]
              },
              "evidence_ids": {
                "type": "array",
                "items": {
                  "type": "string",
                  "minLength": 1
                },
                "uniqueItems": true
              }
            }
          }
        },
        "career_stage": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        }
      }
    },
    "targets": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "industries",
        "roles",
        "employers",
        "locations",
        "employment_types",
        "work_arrangements",
        "seniority",
        "excluded_roles",
        "excluded_industries"
      ],
      "properties": {
        "industries": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "roles": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "employers": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "locations": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "employment_types": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "work_arrangements": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "seniority": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "excluded_roles": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "excluded_industries": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        }
      }
    },
    "preferences": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "salary",
        "commute_max_minutes",
        "travel",
        "schedule",
        "employer_types",
        "languages",
        "custom"
      ],
      "properties": {
        "salary": {
          "type": "object",
          "additionalProperties": false,
          "required": [
            "currency",
            "period",
            "basis",
            "min",
            "max",
            "minimum_is_hard"
          ],
          "properties": {
            "currency": {
              "type": [
                "string",
                "null"
              ],
              "pattern": "^[A-Z]{3}$"
            },
            "period": {
              "enum": [
                "hourly",
                "monthly",
                "annual",
                null
              ]
            },
            "basis": {
              "enum": [
                "gross",
                "net",
                null
              ]
            },
            "min": {
              "type": [
                "number",
                "null"
              ],
              "minimum": 0
            },
            "max": {
              "type": [
                "number",
                "null"
              ],
              "minimum": 0
            },
            "minimum_is_hard": {
              "type": "boolean"
            }
          }
        },
        "commute_max_minutes": {
          "type": [
            "number",
            "null"
          ],
          "minimum": 0
        },
        "travel": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "schedule": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "employer_types": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "languages": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        },
        "custom": {
          "type": "array",
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "id",
              "label",
              "value",
              "importance"
            ],
            "properties": {
              "id": {
                "type": "string",
                "pattern": "^custom_[a-z][a-z0-9_]*$"
              },
              "label": {
                "type": "string",
                "minLength": 1
              },
              "value": {
                "type": [
                  "string",
                  "number",
                  "boolean",
                  "array",
                  "null"
                ],
                "items": {
                  "type": "string"
                }
              },
              "importance": {
                "enum": [
                  "required",
                  "preferred",
                  "exclude"
                ]
              }
            }
          }
        }
      }
    },
    "learning": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "weekly_hours",
        "budget",
        "budget_currency",
        "horizon",
        "preferred_languages"
      ],
      "properties": {
        "weekly_hours": {
          "type": [
            "number",
            "null"
          ],
          "minimum": 0
        },
        "budget": {
          "type": [
            "number",
            "null"
          ],
          "minimum": 0
        },
        "budget_currency": {
          "type": [
            "string",
            "null"
          ],
          "pattern": "^[A-Z]{3}$"
        },
        "horizon": {
          "type": [
            "string",
            "null"
          ],
          "minLength": 1
        },
        "preferred_languages": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          },
          "uniqueItems": true
        }
      }
    },
    "scoring": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "fit_weights",
        "preference_weights"
      ],
      "properties": {
        "fit_weights": {
          "type": "object",
          "required": [
            "domain_experience",
            "role_responsibilities",
            "technical_skills",
            "education_credentials",
            "transferable_skills"
          ],
          "properties": {
            "domain_experience": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "role_responsibilities": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "technical_skills": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "education_credentials": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "transferable_skills": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            }
          },
          "additionalProperties": {
            "type": "number",
            "minimum": 0,
            "maximum": 100
          },
          "propertyNames": {
            "pattern": "^[a-z][a-z0-9_-]*$"
          }
        },
        "preference_weights": {
          "type": "object",
          "required": [
            "compensation",
            "career_growth",
            "role_interest",
            "work_life",
            "employer",
            "location"
          ],
          "properties": {
            "compensation": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "career_growth": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "role_interest": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "work_life": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "employer": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            },
            "location": {
              "type": "number",
              "minimum": 0,
              "maximum": 100
            }
          },
          "additionalProperties": {
            "type": "number",
            "minimum": 0,
            "maximum": 100
          },
          "propertyNames": {
            "pattern": "^[a-z][a-z0-9_-]*$"
          }
        }
      }
    },
    "enabled_modules": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "enum": [
          "career-job-search",
          "career-job-matching",
          "career-company-research",
          "career-skill-gap",
          "career-cv-interview",
          "career-roadmap"
        ]
      }
    }
  }
};
