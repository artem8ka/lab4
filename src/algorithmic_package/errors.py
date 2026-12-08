class StructureError(Exception):
    pass

class EmptyStack(StructureError):
    '''Operation on an empty stack'''
    pass


class GeneratorError(Exception):
    pass

class NegativeSize(GeneratorError):
    '''Negative list size'''
    pass