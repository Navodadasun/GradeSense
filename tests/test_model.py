from model import predict_grade

def test_average_student():
    input_data = {
        "studytime": 2,
        "absences": 5,
        "G1": 12,
        "G2": 13
    }
    prediction = predict_grade(input_data)
    assert 12 <= prediction <= 14


def test_high_performing_student():
    input_data = {
        "studytime": 4,
        "absences": 0,
        "G1": 18,
        "G2": 19
    }
    prediction = predict_grade(input_data)
    assert 18 <= prediction <= 20


def test_low_performing_student():
    input_data = {
        "studytime": 1,
        "absences": 15,
        "G1": 6,
        "G2": 7
    }
    prediction = predict_grade(input_data)
    assert 6 <= prediction <= 8


def test_high_absences_effect():
    input_data = {
        "studytime": 3,
        "absences": 20,
        "G1": 14,
        "G2": 13
    }
    prediction = predict_grade(input_data)
    assert prediction < 14


def test_min_edge_case():
    input_data = {
        "studytime": 1,
        "absences": 0,
        "G1": 0,
        "G2": 0
    }
    prediction = predict_grade(input_data)
    assert prediction >= 0


def test_max_edge_case():
    input_data = {
        "studytime": 4,
        "absences": 0,
        "G1": 20,
        "G2": 20
    }
    prediction = predict_grade(input_data)
    assert prediction <= 20
