from multiprocessing import Pool

def train(data):

    total = sum(data)

    return total


def run_training():

    dataset = [
        [10,20,30],
        [40,50,60],
        [70,80,90],
        [100,110,120]
    ]

    with Pool(4) as p:
        results = p.map(train, dataset)

    return results