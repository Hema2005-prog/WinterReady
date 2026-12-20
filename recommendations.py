def get_recommendations(risk):

    if risk == "HIGH":
        return [
            "Wear multiple layers of warm clothing.",
            "Cover your hands, feet and face.",
            "Avoid unnecessary outdoor exposure.",
            "Monitor official weather warnings."
        ]

    elif risk == "MODERATE":
        return [
            "Wear suitable warm clothing.",
            "Carry a jacket when going outside.",
            "Check weather conditions regularly.",
            "Stay hydrated."
        ]

    else:
        return [
            "No significant cold risk detected.",
            "Continue monitoring weather updates.",
            "Stay hydrated.",
            "Follow local weather advisories."
        ]