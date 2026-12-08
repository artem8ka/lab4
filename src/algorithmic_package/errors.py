class StructureError(Exception):
    pass

class EmptyStack(StructureError):
    '''Operation on an empty stack'''


class GeneratorError(Exception):
    pass

class NegativeSize(GeneratorError):
    '''Negative list size'''
