initiateSpinPayload = {
    "type": 4,
    "data": {
        "content": "Choose an option to spin the wheel:",
        "flags": 64,
        "components": [
            {
                "type": 1,
                "components": [
                    {
                        "type": 2,
                        "label": "Make a new wheel",
                        "style": 3,
                        "custom_id": "btn_option_new",
                    },
                    {
                        "type": 2,
                        "label": "View saved wheels",
                        "style": 1,
                        "custom_id": "btn_option_existing",
                    },
                ],
            }
        ],
    },
}

wheelListPayload = {
    "type": 4,
    "data": {
        "content": "Choose a wheel from your saved options:",
        "flags": 64,
        "components": [
            {
                "type": 1,
                "components": [
                    {
                        "type": 3,
                        "id": 2,
                        "custom_id": "wheel_select",
                        "placeholder": "Select a wheel",
                        "options": [
                            {
                                "label": "Wheel 1",
                                "value": "wheel_1",
                                "description": "ToA, CoX, Vardorvis, Duke",
                            },
                            {
                                "label": "Wheel 2",
                                "value": "wheel_2",
                                "description": "Muspah, Slayer, Doom, Duke",
                            },
                        ],
                    }
                ],
            }
        ],
    },
}
