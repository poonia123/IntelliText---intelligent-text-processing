from queue import PriorityQueue

class SentenceCorrector(object):
    def __init__(self, cost_fn, conf_matrix):
        self.conf_matrix = conf_matrix
        self.cost_fn = cost_fn
        # You should keep updating following variable with best string so far.
        self.best_state = None  
        self.bestcosts=0

    def search(self, start_state):
        """
        :param start_state: str Input string with spelling errors
        """
        # You should keep updating self.best_state with best string so far.
        char_archive={}
        ch ='a'
        for i in range(26):
            x= chr(ord(ch)+i)
            char_archive[x]=[]
        for i in range(26):
            x= chr(ord(ch)+i)
            for j in range(len(self.conf_matrix[x])):
                c = self.conf_matrix[x][j]
                char_archive[c].append(x)
                
        end_index = []
        start_index = []
        ## start_index[i] stores the starting index of (i+1)th word
        ## end_index[i] stores the ending index of (i+1)th word
        for i in range(len(start_state)):
            if( (i == len(start_state) -1) and ( start_state[i] != " ")):
                     end_index.append(i)
            elif ( (start_state[i] != " " ) and (start_state[i+1] == " ") ):
                     end_index.append(i)
                     
            if( (i == 0) and ( start_state[i] != " ")):
                     start_index.append(i)
            elif ( (start_state[i] != " " ) and (start_state[i-1] == " ") ):
                     start_index.append(i)
            

        self.best_state = start_state
        self.bestcosts = self.cost_fn(start_state)
        size_pq = 256           ## number of best improvements of each word stored in the frontier for a particular depth.
        frontier = [ [start_state[start_index[i] : end_index[i]+1]] for i in range(len(end_index))]

        
        for depth in range(5):  
            for i in range(len(frontier)):
 
                best_in_front = start_state
                for ii in range(len(frontier)):
                    best_in_front = best_in_front[:start_index[ii]] + frontier[ii][0] +  best_in_front[end_index[ii]+1:]
                ## best_in_front is formed by using best improvement of each word in the current frontier(of each word).
                
                best_cost = self.cost_fn(best_in_front)
                if( best_cost < self.bestcosts):
                    self.bestcosts = best_cost
                    self.best_state = best_in_front
                ## updating self.best_state whenever we get a state closer to the ideal state (according to the cost_fn).
                PQ = PriorityQueue()
                visited =  { }
                for j in range(len( frontier[i] )):
                    ##  inserting all elements of the current frontier(of (i+1)th word) in the PQ.
                    ## inserting any improvements made in the elements of the current frontier(of (i+1)th word) in the PQ.
                    
                    current_word = frontier[i][j]
                    visited[current_word] = True
                    str = best_in_front[:start_index[i]] + current_word + best_in_front[end_index[i]+1:]
                    cost = self.cost_fn(str)
                    PQ.put((cost,current_word))
                    if( self.bestcosts >= cost):
                        self.bestcosts = cost
                        self.best_state = str
                    ## updating self.best_state whenever we get a state closer to the ideal state (according to the cost_fn).
                    for k in range(len(current_word)):
                        ch = current_word[k]
                        for l in range(len(char_archive[ch])):
                            w = char_archive[ch][l]
                            new_word = current_word[:k] + w + current_word[k+1:]
                            str = best_in_front[:start_index[i]] + new_word + best_in_front[end_index[i]+1:] 
                            if new_word not in visited:
                                visited[new_word] = True
                                cost = self.cost_fn(str)
                                if( self.bestcosts >= cost):
                                    self.bestcosts = cost
                                    self.best_state = str
                                ## updating self.best_state whenever we get a state closer to the ideal state (according to the cost_fn).
                                PQ.put( (cost , new_word))
                new_front_i = []
                for m in range(size_pq):
                    c,s = PQ.get()
                    new_front_i.append(s)
                    if(PQ.qsize() == 0):
                        break
                ## using the top size_pq improvements present in PQ for updating the frontier(of (i+1)th word).
                frontier[i] = new_front_i
            size_pq = size_pq//4


