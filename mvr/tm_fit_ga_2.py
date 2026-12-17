#experimental is now now passed as an arg instead of a global variable,
# and DEAP classes/toolbox are created only when needed.
 

from deap import base, creator, tools, algorithms
import random
from mvr import trace_analysis as at


def params(low,up):
    return [random.uniform(a,b) for a,b in zip(low,up)]


IND_SIZE = 3 # --> check, U, D and F

# Parameter bounds from Barros-Zulaica et al. (2019)
# Parameter order: U, F, D

LOW_INIT = [0.0, 0.0, 0.0]

UP_INIT = [1.0, 2000.0, 1000.0]

# Mutation bounds
LOW_MUTATE = LOW_INIT.copy()
UP_MUTATE = UP_INIT.copy()

# Crossover probability, mutation probability and generations
CXPB, MTPB, NGEN = 0.5, 0.3, 500


# # We will create a new set of 500 UDFs. From them we will compute the possible maximum of the trace that this create
# # and after we will compare them with the real peaks that we have in the real mean-trace

def evaluate(test, experimental, delta_t_array,fitness_func=at.compute_fitness):
    
    # Avoid division by zero
    if min(test) <= 0:
        return (float("inf"),)

    fitness_val, sim_peaks = fitness_func(test[0], test[1],test[2], experimental,delta_t_array) #u_se,fac,dep, trace_peaks 
    return (fitness_val,)


def build_toolbox(experimental, delta_t_array,fitness_func=at.compute_fitness):
    """
    Build the DEAP classes and toolbox only when a fit is requested.
    it allows repeated calls from a notebook without DEAP class overwrite warnings
    """

    if not hasattr(creator, "MVRFitnessMin"):
        creator.create("MVRFitnessMin",base.Fitness,weights=(-1.0,))

    if not hasattr(creator, "MVRIndividual"):
        creator.create("MVRIndividual",list,fitness=creator.MVRFitnessMin)

    toolbox = base.Toolbox()

    toolbox.register("attribute",params,LOW_INIT,UP_INIT)
    toolbox.register("individual",tools.initIterate,creator.MVRIndividual, toolbox.attribute)
    toolbox.register("population",tools.initRepeat,list,toolbox.individual)

#same as legacy
    toolbox.register('mate',tools.cxTwoPoint)
    toolbox.register('mutate',tools.mutPolynomialBounded,eta=0.5,low=LOW_MUTATE,up=UP_MUTATE,indpb=0.1)
    toolbox.register('select',tools.selTournament,tournsize=3)
    toolbox.register('evaluate',evaluate,experimental=experimental, delta_t_array=delta_t_array, fitness_func=fitness_func)

    return toolbox


def main_ga(experimental, delta_t_array, iter=1, generations=NGEN, seed=None, population=2000,fitness_func=at.compute_fitness):
    """
    Fit U, F and D to the supplied experimental peak values using a genetic algorithm.
    """
    if len(experimental) == 0:
        return [0.,0.,0.,0.,0.,0.,0.] #does this need to be customised for different trains?

    if iter < 1:
        raise ValueError("iter must be at least 1")

    toolbox = build_toolbox(experimental,delta_t_array,fitness_func) #added

    club = None

    for run in range(iter):

        # Optional seed for reproducible testing
        if seed is not None:
            random.seed(seed + run)

        # Run genetic algorithm
        pop, _ = algorithms.eaSimple(toolbox.population(n=population),toolbox,
                                     cxpb=CXPB,mutpb=MTPB,ngen=generations,verbose=False)

        # Best individual from the final generation
        best = tools.selBest(pop, 1)[0]

        # Retain the lowest fitting error across runs
        if club is None or best.fitness.values[0] < club[3]:
            club = [*best, best.fitness.values[0]]

    return club

