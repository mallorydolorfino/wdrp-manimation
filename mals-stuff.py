from manim import *

class markovvideo(Scene):
    def construct(self):
        # self.history()
        # self.wait(1)
        # self.clear()
        # self.wait(1)
        # self.stochastic_process()
        # self.wait(1)
        # self.clear()
        # self.wait(1)
        # self.threeexamples()   
        # self.wait(1)
        # self.clear()
        # self.wait(1)        
        # self.weather()    
        # self.wait(1)
        # self.clear()
        # self.wait(1)
        self.textgen()
        # self.wait(1)
        # self.clear()
        # self.wait(1)
        # self.disease()
        # self.wait(1)
        # self.clear()
        # self.wait(1)
        # self.outro()
        self.wait(4)

    def history(self):
        markov = SVGMobject(r"./media/images/markovdrawing4.svg")
        markov.set_stroke(PURPLE, width=2)
        markov.set_fill(PURPLE, opacity=0)
        markov.set_width(4)
        thoughtbubble = SVGMobject(r"./media/images/thoughtbubble.svg")
        thoughtbubble.set_stroke(WHITE)
        thoughtbubble.set_fill(WHITE, opacity=1)
        thoughtbubble.set_width(4)
        thoughtbubble.rotate(-PI/16)
        thoughtbubble.next_to(markov.get_center()+[0.61,2.11,0])
        group = VGroup(markov, thoughtbubble)
        self.play(Write(markov, run_time=4))
        self.play(FadeIn(thoughtbubble))
        self.wait(2)
        t0 = MathTable([["7788","12212","1365","5788"]],
            col_labels=[Text("V", weight=BOLD), Text("C", weight=BOLD),
                Text("VV"), Text("CC")])
        t0.scale(0.75)
        t0.shift(RIGHT*3)
        t1 = MathTable([["38.94\%","61.06\%","6.82\%","28.94\%"]],
            col_labels=[Text("V", weight=BOLD), Text("C", weight=BOLD),
                Text("VV"), Text("CC")])
        t1.scale(0.75)
        t1.shift(RIGHT*3)    
        self.play(group.animate.shift(LEFT*4))
        self.add(t0)
        self.play(Transform(t0,t1))
        self.wait(2)

    def definitions(self):
        font_size = 25
        wait_time = 2
        text = Text("Definitions", font_size=60).to_edge(UP)
        self.play(Write(text))

        g = VGroup(
            Text("Event: ", font_size=font_size),
            Text("Something that happens", font_size=font_size),

            Text("State: ", font_size=font_size),
            Text("The value of a variable at time t", font_size=font_size),

            Text("State space: ", font_size=font_size),
            Text("The set of all states", font_size=font_size),

            Text("Probability: ", font_size=font_size),
            Text("The best guess of whether the event occurs", font_size=font_size),

            Text("Stochastic process: ", font_size=font_size),
            Text("A random variable that changes over time", font_size=font_size),

            BulletedList(r'$x_t$ is a random variable that depends on $t$', font_size=1.5*font_size)

        )
        g.arrange(direction=DOWN, buff=0.15, aligned_edge=LEFT).next_to(text, DOWN, buff=1).to_edge(LEFT, buff=1)
        self.play(Write(g[0]))
        self.play(Write(g[1].next_to(g[0], RIGHT, buff=0.5)))
        self.wait(wait_time)
        self.play(Write(g[2]))
        self.play(Write(g[3].next_to(g[2], RIGHT, buff=0.5)))
        self.wait(wait_time)
        self.play(Write(g[4]))
        self.play(Write(g[5].next_to(g[4], RIGHT, buff=0.5)))
        self.wait(wait_time)
        self.play(Write(g[6]))
        self.play(Write(g[7].next_to(g[6], RIGHT, buff=0.5)))
        self.wait(wait_time)
        self.play(Write(g[8]))
        self.play(Write(g[9].next_to(g[8], RIGHT, buff=0.5)))

        self.play(Write(g[10].shift(RIGHT * 0.5)))

        self.wait(wait_time)

    def stochastic_process(self):
        font_size = 25
        wait_time = 0.1
        title = VGroup(
            Text("A Markov Chain is a stochastic process", font_size=2*font_size),
            Text("where the next state depends only the", font_size=2*font_size),
            Text("current state", font_size=2*font_size)).arrange(DOWN, center=True) 
        self.play(Write(title.move_to([0,0,0])))
        self.play(title.animate.to_edge(UP))
        self.wait(wait_time)
        self.play(Write(Tex(r'$P(X_{t+1} = j | X_t = i)$', font_size=2*font_size).move_to([0, -0.3, 0])))
        transprob = VGroup(
            Text("This probability is called the", font_size=1.75*font_size),
            Text("transition probability from state i to state j", font_size=1.75*font_size, 
                 t2c={"transition probability": PURPLE, "from state i to state j": WHITE})
        ).arrange(DOWN, center=True)
        transprob.move_to([0,-2,0])
        # self.play(Write(transprob))

    def threeexamples(self):
        title = Text("Three Examples", font_size = 50, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))
        blist = BulletedList("Weather Prediction", "Text Generation", "Epidemiology", 
                    height=5, width=5, buff=1.7, dot_scale_factor=2,)
        blist.move_to([-3.5,-0.1,0])
        self.play(Write(blist))

    def weather(self):
        title = Text("Weather Prediction", font_size = 50, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))

        sun = SVGMobject(r"./media/images/sundrawing.svg")
        sun.set_color(ORANGE)
        sun.set_height(5)

        cloud = SVGMobject(r"./media/images/clouddrawing.svg")
        cloud.set_color(WHITE)
        cloud.set_width(5)

        rain = SVGMobject(r"./media/images/raindrawing.svg")
        rain.set_color(GRAY)
        rain.set_width(5)


        self.play(FadeIn(sun))
        self.wait(0.5)
        self.play(FadeOut(sun))
        self.wait(0.5)
        self.play(FadeIn(cloud))
        self.wait(0.5)
        self.play(FadeOut(cloud))
        self.wait(0.5)
        self.play(FadeIn(rain))
        self.wait(0.5)
        self.play(FadeOut(rain))
        self.wait(0.5)

        vertices = ["S", "C", "R"]
        edges = [("S", "C"), ("C", "R"), ("R", "S")]
        g = Graph(vertices, edges, labels=True, layout="circular",
                vertex_config={"S": {"fill_color": PURPLE},
                               "C": {"fill_color": PURPLE},
                               "R": {"fill_color": PURPLE},},
                  edge_config={("S", "C"): {"stroke_color": PURPLE},
                               ("C", "R"): {"stroke_color": PURPLE},
                               ("R", "S"): {"stroke_color": PURPLE}})
        g.scale(0.75)      
        sarc = Ellipse(width=0.9, height=1, color=PURPLE).rotate(-PI/2).next_to(g.vertices["S"].get_center() + [-0.2,0,0])
        sarc.z_index = -1

        carc = Ellipse(width=0.9, height=1, color=PURPLE).rotate(PI/4.5).next_to(g.vertices["C"].get_center() + [-1,0.35,0])
        carc.z_index = -1

        rarc = Ellipse(width=0.9, height=1, color=PURPLE).rotate(-PI/4).next_to(g.vertices["R"].get_center() + [-1,-0.3,0])
        rarc.z_index = -1

        graphgroup = VGroup(
            g, sarc, carc, rarc
        )
        self.play(Create(g), Create(sarc), Create(carc), Create(rarc))
        self.play(graphgroup.animate.move_to([-3,0,0]))
        matrix = MathTex(r"\bordermatrix{\text{ } & S & C & R \cr S & 0.6 & 0.3 & 0.1  \cr C & 0.2 & 0.4 & 0.4 \cr R & 0.3 & 0.4 & 0.3}")
        matrix.move_to([3,0,0])    
        self.play(Create(matrix))
        self.wait(2)

        t0 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["0","0","0"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t0.scale(0.6)
        t0.move_to([2.8, -2, 0])

        t1 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["0","0","1"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t1.scale(0.6)
        t1.move_to([2.8, -2, 0])

        t2 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["0","0","2"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t2.scale(0.6)
        t2.move_to([2.8, -2, 0])

        t3 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["0","1","2"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t3.scale(0.6)
        t3.move_to([2.8, -2, 0])     

        t4 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["0","1","3"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t4.scale(0.6)
        t4.move_to([2.8, -2, 0])    

        t5 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["0","1","4"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t5.scale(0.6)
        t5.move_to([2.8, -2, 0]) 

        t6 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["1","1","4"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t6.scale(0.6)
        t6.move_to([2.8, -2, 0])     

        t7 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["2","1","4"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t7.scale(0.6)
        t7.move_to([2.8, -2, 0])          

        t8 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["2","2","4"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t8.scale(0.6)
        t8.move_to([2.8, -2, 0])    

        t9 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["3","2","4"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t9.scale(0.6)
        t9.move_to([2.8, -2, 0])    

        t10 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["3","3","4"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t10.scale(0.6)
        t10.move_to([2.8, -2, 0])    

        t450 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["169","162","119"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD)])
        t450.scale(0.6)
        t450.move_to([2.8, -2, 0])    

        tfin = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["169","162","119"],
            ["38","36","26"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD), Text("Percent occurred", weight=BOLD)])
        tfin.scale(0.5)
        tfin.move_to([2.8, 0, 0])    

        tfin2 = MathTable(
            [[r"\text{S}", r"\text{C}", r"\text{R}"],
            ["1223","1160","867"],
            ["38","36","26"]],
            row_labels=[Text("Weather type", weight=BOLD), Text("Occurrences", weight=BOLD), Text("Percent occurred", weight=BOLD)])
        tfin2.scale(0.5)
        tfin2.move_to([2.8, 0, 0])    

        self.play(matrix.animate.scale(0.75), matrix.animate.move_to([3,1,0]))
        self.play(Create(t0))
        self.wait(2)

        self.play(g.vertices["R"][0].animate.set_color(RED), g.vertices["R"][1].animate.set_color(BLACK),
                  Transform(t0,t1))
        self.wait(0.5)
        self.play(rarc.animate.set_color(RED), Transform(t0,t2))
        self.wait(0.5)
        self.play(g.vertices["R"][0].animate.set_color(PURPLE), g.vertices["R"][1].animate.set_color(BLACK), rarc.animate.set_color(PURPLE),
                  g.edges[("C","R")].animate.set_color(RED), g.vertices["C"][0].animate.set_color(RED), g.vertices["C"][1].animate.set_color(BLACK),
                  Transform(t0,t3))
        self.play(g.vertices["C"][0].animate.set_color(PURPLE), g.vertices["C"][1].animate.set_color(BLACK),
                  g.edges[("C","R")].animate.set_color(RED), g.vertices["R"][0].animate.set_color(RED), g.vertices["R"][1].animate.set_color(BLACK),
                  Transform(t0,t4))
        self.wait(0.5)       
        self.play(rarc.animate.set_color(RED), g.edges[("C","R")].animate.set_color(PURPLE),
                  Transform(t0,t5))
        self.wait(0.5)  
        self.play(g.vertices["R"][0].animate.set_color(PURPLE), g.vertices["R"][1].animate.set_color(BLACK), rarc.animate.set_color(PURPLE),
                  g.edges[("R","S")].animate.set_color(RED), g.vertices["S"][0].animate.set_color(RED), g.vertices["S"][1].animate.set_color(BLACK),
                  Transform(t0,t6))
        self.wait(0.5)      
        self.play(sarc.animate.set_color(RED), g.edges[("R","S")].animate.set_color(PURPLE),
                  Transform(t0,t7))
        self.wait(0.5)              
        self.play(g.vertices["S"][0].animate.set_color(PURPLE), g.vertices["S"][1].animate.set_color(BLACK), sarc.animate.set_color(PURPLE),
                  g.edges[("S","C")].animate.set_color(RED), g.vertices["C"][0].animate.set_color(RED), g.vertices["C"][1].animate.set_color(BLACK),
                  Transform(t0,t8))
        self.wait(0.5)     
        self.play(g.vertices["C"][0].animate.set_color(PURPLE), g.vertices["C"][1].animate.set_color(BLACK),
                  g.edges[("S","C")].animate.set_color(RED), g.vertices["S"][0].animate.set_color(RED), g.vertices["S"][1].animate.set_color(BLACK),
                  Transform(t0,t9))
        self.wait(0.5)   
        self.play(g.vertices["S"][0].animate.set_color(PURPLE), g.vertices["S"][1].animate.set_color(BLACK),
                  g.edges[("S","C")].animate.set_color(RED), g.vertices["C"][0].animate.set_color(RED), g.vertices["C"][1].animate.set_color(BLACK),
                  Transform(t0,t10))
        self.wait(0.5) 
        self.play(g.vertices["C"][0].animate.set_color(PURPLE), g.vertices["C"][1].animate.set_color(BLACK),
                  g.edges[("S","C")].animate.set_color(PURPLE), Transform(t0, t450))
        self.wait(0.5)     
        self.play(FadeOut(matrix), t0.animate.move_to([2.8,0,0]), FadeTransform(t0, tfin))
        self.play(Transform(tfin,tfin2))

    def textgen(self):
        title = Text("Text Generation", font_size = 50, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))

        snippet0 = '''I have something at 1:30
I have nothing at night
I have nothing to report except how relaxed I've been
I have soccer tonight but otherwise nothing
We have nothing in common
We need to get a mic for Artemis
We get pizza
We can do there'''

        snippet1 = '''{"I have": ["something", "nothing",
"nothing", "soccer"], 
"have something": ["at"], 
"something at": ["1:30."], 
"at 1:30.": ["I"], 
"1:30. I": ["have"], 
"have nothing": ["at", "to", "in"], 
"nothing at": ["night."], 
"at night.": ["I"], 
"night. I": ["have"], 
"nothing to": ["report"], 
"to report": ["except"], 
"report except": ["how"], 
"except how": ["relaxed"], 
"how relaxed": ["i've"], 
"relaxed i've": ["been."], 
'''

        snippet2 = '''"i've been.": ["I"], 
"been. I": ["have"], 
"have soccer": ["tonight"], 
"soccer tonight": ["but"],
"tonight but": ["otherwise"],
"but otherwise": ["nothing."], 
"otherwise nothing.": ["We"], 
"nothing. We": ["have"], 
"We have": ["nothing"], 
"nothing in": ["common."], 
"in common.": ["We"], 
"common. We": ["need"], 
"We need": ["to"], 
"need to": ["get"], 
"to get": ["a"],
"get a": ["mic"], 
"a mic": ["for"],'''

        snippet3 = '''"mic for": ["artemis."], 
"for artemis.": ["We"], 
"artemis. We": ["get"], 
"We get": ["pizza."], 
"get pizza.": ["We"], 
"pizza. We": ["can"], 
"We can": ["do"], 
"can do": ["there."]}'''

        code_mobject0 = Code(
            code_string=snippet0,
            language="text",
            background="rectangle",
            formatter_style="dracula"
        )
        code_mobject0.move_to([0,0,0]).scale(0.85)
    
        code_mobject1 = Code(
            code_string=snippet1,
            language="typescript",
            background="rectangle",
            formatter_style="dracula",
        )
        code_mobject1.move_to([-3,0,0]).scale(0.85)

        code_mobject2 = Code(
            code_string=snippet2,
            language="typescript",
            background="rectangle",
            formatter_style="dracula",
            line_numbers_from=17
        )
        code_mobject2.move_to([3.7,-.2,0]).scale(0.85)

        code_mobject3 = Code(
            code_string=snippet3,
            language="typescript",
            background="rectangle",
            formatter_style="dracula",
            line_numbers_from=33
        )
        code_mobject3.scale(0.85).move_to([0,0,0])        


        self.play(Create(code_mobject0, run_time=2))
        self.wait(2)
        self.play(FadeOut(code_mobject0))
        self.play(Create(code_mobject1, run_time=2))
        self.play(Create(code_mobject2, run_time=2))
        self.wait(2)
        self.play(FadeOut(code_mobject1), FadeOut(code_mobject2))
        self.play(Create(code_mobject3, run_time=2))
        self.wait(2)
        self.play(FadeOut(code_mobject3))
        self.wait(0.5)
        print(Code.get_styles_list())

        text1 = Text("'We have nothing at night'", font_size=35, color=PURPLE).move_to([-4,1.4,0]).rotate(PI/9)
        text2 = Text("'I have nothing in common'", font_size=35, color=PURPLE).move_to([4,1.2,0]).rotate(-PI/9)
        text3 = Text("'We have nothing to report except how relaxed I've been'", font_size=35, color=PURPLE).move_to([0,-0.3,0])
        text4 = Text("'We get pizza'", font_size=35, color=PURPLE).move_to([-3.7,-2,0]).rotate(-PI/11)
        text5 = Text("'We can do there'", font_size=35, color=PURPLE).move_to([4,-1.8,0]).rotate(PI/11)

        self.add(text1)
        self.add(text2)
        self.add(text3)
        self.add(text4)
        self.add(text5)
        self.wait(1)
        self.play(FadeToColor(text1, RED), FadeToColor(text2, RED), FadeToColor(text3, RED))

    def disease(self):
        title = Text("Epidemiology (SIR Model)")
        title.to_edge(UP)
        self.play(Write(title))
        squirrel = SVGMobject(r"./media/images/squirrel.svg")
        squirrel.set_color(ORANGE)
        squirrel.set_height(5)
        self.play(FadeIn(squirrel))
        self.wait(1.5)

        sickeye = SVGMobject(r"./media/images/sickeye.svg")
        sickeye.set_color(BLACK)
        sickeye.set_height(0.3)
        sickeye.move_to([-1.2,1.7,0])
        self.play(FadeIn(sickeye))
        self.wait(1.5)
        self.play(FadeOut(sickeye))

        vaccine = SVGMobject(r"./media/images/vaccine.svg")
        vaccine.set_color(BLUE)
        vaccine.set_height(1)
        vaccine.move_to([-2.2,2,0])
        vaccine.rotate(-PI/2)
        self.play(FadeIn(vaccine))
        self.wait(1.5)
        self.play(FadeOut(squirrel), FadeOut(vaccine))

        popsize = MathTex(r"N = \text{population size}", font_size=50)
        susceptiblenumber = MathTex(r"S_t = \#\text{susceptible}", font_size=50)
        infectednumber = MathTex(r"I_t = \#\text{infected}", font_size=50)
        recoverednumber = MathTex(r"R_t = \#\text{recovered}", font_size=50)

        popsize.scale(1.2)
        susceptiblenumber.scale(1.2) 
        infectednumber.scale(1.2)
        recoverednumber.scale(1.2) 

        box = Rectangle(width=3, height=4, color=PURPLE)
        box.move_to([-5,-0.2,0])

        self.play(Write(popsize))        
        self.wait(1.5)
        self.play(FadeIn(box), popsize.animate.scale(0.5).move_to([-5,1.3,0]))
        self.play(Write(susceptiblenumber))
        self.wait(1.5)
        self.play(susceptiblenumber.animate.scale(0.5).move_to([-5.04,0.3,0]))
        self.play(Write(infectednumber))
        self.wait(1.5)
        self.play(infectednumber.animate.scale(0.5).move_to([-5.25,-0.7,0]))
        self.play(Write(recoverednumber))
        self.wait(1.5)
        self.play(recoverednumber.animate.scale(0.5).move_to([-5.102,-1.7,0]))

        grid = Axes(
            x_range=[0, 20, 1],  
            y_range=[0, 20, 1],
            x_length=5,
            y_length=5,
            tips=False,
            axis_config={"include_ticks": False},
        )

        grid.move_to([1,-0.2,0])

        y_label = grid.get_y_axis_label("I", edge=LEFT, direction=LEFT, buff=0.4)
        x_label = grid.get_x_axis_label("S")
        grid_labels = VGroup(x_label, y_label)

        lines = VGroup()
        for n in np.arange(1, 20, 1):
            lines += grid.get_horizontal_line(grid @ (20,n,0), line_func=Line)
            lines += grid.get_vertical_line(grid @ (n,20,0), line_func=Line)

        graph = grid.plot(lambda x: 15-x, color=PURPLE, x_range=[0,15], stroke_width=5)
        hor_bound = grid.get_horizontal_line(grid @ (15,0,0), line_func=Line, color=PURPLE, stroke_width=5)
        ver_bound = grid.get_vertical_line(grid @ (0,15,0), line_func=Line, color=PURPLE, stroke_width=5)

        self.add(grid, grid_labels, lines)
        self.play(FadeIn(graph), FadeIn(hor_bound), FadeIn(ver_bound))

        dot1 = Dot(point=grid @ (3, 4, 0), color=RED)
        dot2 = Dot(point=grid @ (9, 3, 0), color=RED)
        dot3 = Dot(point=grid @ (2, 10, 0), color=RED)
        dot4 = Dot(point=grid @ (15, 0, 0), color=RED)

        self.play(FadeIn(dot1))
        self.wait(1)
        self.play(FadeOut(dot1))
        self.play(FadeIn(dot2))
        self.wait(1)
        self.play(FadeOut(dot2))
        self.play(FadeIn(dot3))
        self.wait(1)
        self.play(FadeOut(dot3))
        self.play(FadeIn(dot4))
        self.wait(1)
        self.play(FadeOut(dot4))
        self.play(FadeOut(graph), FadeOut(hor_bound), FadeOut(ver_bound), FadeOut(lines), FadeOut(grid_labels), FadeOut(grid.x_axis), FadeOut(grid.y_axis))

        transprob1 = MathTex(r"P((S_{t+1},I_{t+1}) = (S_t-1,I_t+1)) = \beta I_t S_t/N")
        transprob2 = MathTex(r"P((S_{t+1},I_{t+1}) = (S_t,I_t-1)) = \gamma I_t")
        transprob3 = MathTex(r"P((S_{t+1},I_{t+1}) = (S_t+1,I_t-1)) = b I_t ")
        transprob4 = MathTex(r"P((S_{t+1},I_{t+1}) = (S_t+1,I_t)) = b(N-S_t-I_t)")
        transprob5 = MathTex(r"P((S_{t+1},I_{t+1}) = (S_t,I_t)) = 1-\beta I_t S_t/N - [\gamma I_t+b(N-S_t)]")
        transprob1.move_to([1.7,1.5,0]).scale(0.7)
        transprob2.next_to(transprob1, DOWN, MED_LARGE_BUFF).scale(0.7)
        transprob3.next_to(transprob2, DOWN, MED_LARGE_BUFF).scale(0.7)
        transprob4.next_to(transprob3, DOWN, MED_LARGE_BUFF).scale(0.7)
        transprob5.next_to(transprob4, DOWN, MED_LARGE_BUFF).scale(0.7)

        self.play(FadeIn(transprob1))
        self.wait(1)
        self.play(FadeIn(transprob2))
        self.wait(1)
        self.play(FadeIn(transprob3))
        self.wait(1)
        self.play(FadeIn(transprob4))
        self.wait(1)
        self.play(FadeIn(transprob5))
        self.play(FadeOut(transprob1), FadeOut(transprob2), FadeOut(transprob3),
            FadeOut(transprob4), FadeOut(transprob5))

        longterm = MathTex(r"t \to \infty")
        behavior1 = MathTex(r"S_t \to N")
        behavior2 = MathTex(r"R_t \to 0")

        longterm.move_to([1.6,0.8,0])
        behavior1.next_to(longterm, DOWN, MED_LARGE_BUFF)
        behavior2.next_to(behavior1, DOWN, MED_LARGE_BUFF)

        self.play(FadeIn(longterm))
        self.play(FadeIn(behavior1), FadeIn(behavior2))

    def outro(self):
        title = Text("Sources", font_size = 50, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))
        blist = BulletedList(r"https://healeycodes.com/generating-text-with-markov-chains", 
                             r"Mathematical Epidemiology, Brauer, van den Driessche, Wu",
                             r"https://www.americanscientist.org/article/first-links-in-the-markov-chain",
                             r"https://www.ifa.com/articles/poem\_that\_became\_framework\_andrey\_markov\_ep18", 
                    height=4.7, width=5, buff=.7, dot_scale_factor=2, font_size=50)
        blist.move_to([-1.3,-0.2,0])
        blist.scale(2)
        self.play(Write(blist))




# class mcgraph(Scene):
    # def construct(self):
    #     matrix = MathTex(r"\bordermatrix{\text{ } & H & M & F & C \cr H & 0.6 & 0.1 & 0.05 & 0.25 \cr M & 0.05 & 0.8 & 0.1 & 0.05 \cr F & 0.2 & 0.1 & 0.5 & 0.2 \cr C & 0.1 & 0.2 & 0.3 & 0.4}")
    #     matrix.scale(0.75)
    #     matrix.move_to([3.5,0,0])

    #     vertices = ["H", "M", "F", "C"]
    #     edges = [("H", "M"), ("H", "F"), ("H", "C"),
    #                 ("M", "F"), ("M", "C"), ("F", "C")]
    #     g = Graph(vertices, edges, labels=True, layout="circular",
    #             vertex_config={"H": {"fill_color": PURPLE},
    #                            "M": {"fill_color": PURPLE},
    #                            "F": {"fill_color": PURPLE},
    #                            "C": {"fill_color": PURPLE},},
    #               edge_config={("H", "M"): {"stroke_color": PURPLE},
    #                            ("H", "F"): {"stroke_color": PURPLE},
    #                            ("H", "C"): {"stroke_color": PURPLE},
    #                            ("M", "F"): {"stroke_color": PURPLE},
    #                            ("M", "C"): {"stroke_color": PURPLE},
    #                            ("F", "C"): {"stroke_color": PURPLE}})
    #     g.scale(0.75)
    #     g.next_to(matrix, LEFT, buff=2)

    #     harc = Ellipse(width=0.9, height=1, color=PURPLE).rotate(-PI/2).next_to(g.vertices["H"].get_center() + [-0.2,0,0])
    #     harc.z_index = -1

    #     marc = Ellipse(width=0.9, height=1, color=PURPLE).next_to(g.vertices["M"].get_center() + [-0.68,0.5,0])
    #     marc.z_index = -1

    #     farc = Ellipse(width=0.9, height=1, color=PURPLE).rotate(PI/2).next_to(g.vertices["F"].get_center() + [-1.2,0,0])
    #     farc.z_index = -1

    #     carc = Ellipse(width=0.9, height=1, color=PURPLE).next_to(g.vertices["C"].get_center() + [-0.7,-0.4,0])
    #     carc.z_index = -1

    #     squirrel = SVGMobject(r"./media/images/squirrel.svg")
    #     squirrel.set_color(ORANGE)
    #     squirrel.set_height(0.75)
    #     squirrel.next_to(g.vertices["M"], LEFT, buff=0.05)
    #     squirrel.z_index = 5
        

    #     t0 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["0","0","0","0"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t0.scale(0.5)
    #     t0.move_to([3.2, -1.1, 0])

    #     t1 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["0","0","0","0"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t1.scale(0.5)
    #     t0.move_to([3.2, -1.1, 0])
        

    #     t1 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["1","0","0","0"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t1.scale(0.5)
    #     t1.move_to([3.2, -1.1, 0])

    #     t2 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["1","1","0","0"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t2.scale(0.5)
    #     t2.move_to([3.2, -1.1, 0])

    #     t3 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["1","2","0","0"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t3.scale(0.5)
    #     t3.move_to([3.2, -1.1, 0])

    #     t4 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["1","2","0","1"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t4.scale(0.5)
    #     t4.move_to([3.2, -1.1, 0])

    #     t5 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["1","2","1","1"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t5.scale(0.5)
    #     t5.move_to([3.2, -1.1, 0])

    #     t6 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["1","3","1","1"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t6.scale(0.5)
    #     t6.move_to([3.2, -1.1, 0])

    #     t7 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["2","3","1","1"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t7.scale(0.5)
    #     t7.move_to([3.2, -1.1, 0])

    #     t8 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["2","3","2","1"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t8.scale(0.5)
    #     t8.move_to([3.2, -1.1, 0])

    #     t9 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["3","3","2","1"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t9.scale(0.5)
    #     t9.move_to([3.2, -1.1, 0])

    #     t10 = MathTable(
    #         [[r"\text{M}", r"\text{F}", r"\text{C}", r"\text{H}"],
    #         ["3","4","2","1"]],
    #         row_labels=[Text("Type of tree", weight=BOLD), Text("Occurrences", weight=BOLD)])
    #     t10.scale(0.5)
    #     t10.move_to([3.2, -1.1, 0])

    #     self.play(Write(matrix), Create(g), Create(harc), Create(marc), Create(farc), Create(carc), Create(squirrel))
    #     self.wait(1)
    #     self.play(matrix.animate.scale(0.75).move_to([3.5,1.5,0]))
    #     self.play(Create(t0))
    #     self.wait(1)
    #     self.play(g.vertices["M"][0].animate.set_color(WHITE), g.vertices["M"][1].animate.set_color(BLACK),
    #               Transform(t0,t1))
    #     self.wait(0.5)
    #     self.play(squirrel.animate.next_to(g.vertices["F"], UP, buff=0.05), g.vertices["M"][0].animate.set_color(PURPLE), g.vertices["M"][1].animate.set_color(BLACK),
    #               g.edges[("M","F")].animate.set_color(WHITE), g.vertices["F"][0].animate.set_color(WHITE), g.vertices["F"][1].animate.set_color(BLACK),
    #               Transform(t0,t2))
    #     self.wait(0.5)
    #     self.play(g.vertices["F"][0].animate.set_color(PURPLE), g.vertices["F"][1].animate.set_color(BLACK),
    #               g.edges[("M","F")].animate.set_color(PURPLE),
    #               farc.animate.set_color(WHITE), g.vertices["F"][0].animate.set_color(WHITE), g.vertices["F"][1].animate.set_color(BLACK),
    #               Transform(t0,t3))
    #     self.wait(0.5)
    #     self.play(squirrel.animate.next_to(g.vertices["H"], UP, buff=0.05), g.vertices["F"][0].animate.set_color(PURPLE), g.vertices["F"][1].animate.set_color(BLACK),
    #               farc.animate.set_color(PURPLE),
    #               g.edges[("H","F")].animate.set_color(WHITE), g.vertices["H"][0].animate.set_color(WHITE), g.vertices["H"][1].animate.set_color(BLACK),
    #               Transform(t0,t4))
    #     self.wait(0.5)
    #     self.play(squirrel.animate.next_to(g.vertices["C"], UP, buff=0.05), g.vertices["H"][0].animate.set_color(PURPLE), g.vertices["H"][1].animate.set_color(BLACK),
    #               g.edges[("H","F")].animate.set_color(PURPLE),
    #               g.edges[("H","C")].animate.set_color(WHITE), g.vertices["C"][0].animate.set_color(WHITE), g.vertices["C"][1].animate.set_color(BLACK),
    #               Transform(t0,t5))
    #     self.wait(0.5)
    #     self.play(squirrel.animate.next_to(g.vertices["F"], UP, buff=0.05), g.vertices["C"][0].animate.set_color(PURPLE), g.vertices["C"][1].animate.set_color(BLACK),
    #               g.edges[("H","C")].animate.set_color(PURPLE),
    #               g.edges[("F","C")].animate.set_color(WHITE), g.vertices["F"][0].animate.set_color(WHITE), g.vertices["F"][1].animate.set_color(BLACK),
    #               Transform(t0,t6))
    #     self.wait(0.5)
    #     self.play(squirrel.animate.next_to(g.vertices["M"], LEFT, buff=0.05), g.vertices["F"][0].animate.set_color(PURPLE), g.vertices["F"][1].animate.set_color(BLACK),
    #               g.edges[("F","C")].animate.set_color(PURPLE),
    #               g.edges[("M","F")].animate.set_color(WHITE), g.vertices["M"][0].animate.set_color(WHITE), g.vertices["M"][1].animate.set_color(BLACK),
    #               Transform(t0,t7))
    #     self.wait(0.5)
    #     self.play(squirrel.animate.next_to(g.vertices["C"], UP, buff=0.05), g.vertices["M"][0].animate.set_color(PURPLE), g.vertices["M"][1].animate.set_color(BLACK),
    #               g.edges[("M","F")].animate.set_color(PURPLE),
    #               g.edges[("M","C")].animate.set_color(WHITE), g.vertices["C"][0].animate.set_color(WHITE), g.vertices["C"][1].animate.set_color(BLACK),
    #               Transform(t0,t8))
    #     self.wait(0.5)
    #     self.play(squirrel.animate.next_to(g.vertices["M"], LEFT, buff=0.05), g.vertices["C"][0].animate.set_color(PURPLE), g.vertices["C"][1].animate.set_color(BLACK),
    #               g.edges[("M","C")].animate.set_color(PURPLE),
    #               g.edges[("M","C")].animate.set_color(WHITE), g.vertices["M"][0].animate.set_color(WHITE), g.vertices["M"][1].animate.set_color(BLACK),
    #               Transform(t0,t9))
    #     self.wait(0.5)
    #     self.play(squirrel.animate.next_to(g.vertices["F"], UP, buff=0.05), g.vertices["M"][0].animate.set_color(PURPLE), g.vertices["M"][1].animate.set_color(BLACK),
    #               g.edges[("M","C")].animate.set_color(PURPLE),
    #               g.edges[("M","F")].animate.set_color(WHITE), g.vertices["F"][0].animate.set_color(WHITE), g.vertices["F"][1].animate.set_color(BLACK),
    #               Transform(t0,t10))
    #     self.wait(2)
        
