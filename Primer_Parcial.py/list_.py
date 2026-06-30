from typing import Any, Optional


class List(list):

    __CRITERION_FUNCTION = {}


    def add_criterion(self, key, function):

        self.__CRITERION_FUNCTION[key] = function


    def show(self):

        for element in self:

            print(element)


    def sort_by_criterion(self, criterion=None):

        function = self.__CRITERION_FUNCTION.get(criterion)

        if function:

            self.sort(key=function)

        else:

            self.sort()


    def search(self, value, criterion=None):

        self.sort_by_criterion(criterion)

        function = self.__CRITERION_FUNCTION.get(criterion)

        ini = 0
        fin = len(self)-1

        while ini <= fin:

            medio = (ini+fin)//2

            dato = function(self[medio]) if function else self[medio]

            if dato == value:

                return medio

            elif dato < value:

                ini = medio+1

            else:

                fin = medio-1

        return None


    def delete_value(self, value, criterion=None):

        pos = self.search(value, criterion)

        if pos is not None:

            return self.pop(pos)

        return None


    def size(self):

        return len(self)


    def filter_contain_on_bio(self, values):

        for element in self:

            if any(value in element.bio.lower() for value in values):

                print(element)


    def filter_start_with(self, values):

        for element in self:

            if element.name.startswith(values):

                print(element)