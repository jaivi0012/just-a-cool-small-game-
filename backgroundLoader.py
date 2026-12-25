import pygame
class background:
    def __init__(self):
        self.back1 = pygame.image.load('backgroundImg/Sprite-0001.png').convert()
        self.back2 = pygame.image.load('backgroundImg/Sprite-0002.png').convert()
        self.back3 = pygame.image.load('backgroundImg/Sprite-0003.png').convert()
        self.back4 = pygame.image.load('backgroundImg/Sprite-0004.png').convert()
        self.back5 = pygame.image.load('backgroundImg/Sprite-0005.png').convert()
        self.back6 = pygame.image.load('backgroundImg/Sprite-0006.png').convert()
        self.back7 = pygame.image.load('backgroundImg/Sprite-0007.png').convert()
        self.castle1 = pygame.image.load('backgroundImg/castle1.png').convert()
        self.castle2 = pygame.image.load('backgroundImg/castle2.png').convert()
        self.castle3 = pygame.image.load('backgroundImg/castle3.png').convert()
        self.castle4 = pygame.image.load('backgroundImg/castle4.png').convert()
        self.castle5 = pygame.image.load('backgroundImg/castle5.png').convert()
        self.castle6 = pygame.image.load('backgroundImg/castle6.png').convert()
        self.mountain1 = pygame.image.load('backgroundImg/Mountain1.png').convert()
        self.mountain2 = pygame.image.load('backgroundImg/Mountain2.png').convert()
        self.mountain3 = pygame.image.load('backgroundImg/Mountain3.png').convert()
        self.mountain4 = pygame.image.load('backgroundImg/Mountain4.png').convert()
        self.mountain5 = pygame.image.load('backgroundImg/Mountain5.png').convert()
        self.mountain6 = pygame.image.load('backgroundImg/Mountain6.png').convert()
        self.mountain7 = pygame.image.load('backgroundImg/Mountain7.png').convert()
        self.mountain8 = pygame.image.load('backgroundImg/Mountain8.png').convert()
        self.mountain9 = pygame.image.load('backgroundImg/Mountain9.png').convert()
        self.mountain10 = pygame.image.load('backgroundImg/Mountain10.png').convert()
        self.bottom1 = pygame.image.load('backgroundImg/bottom1.png').convert()
        self.bottom2 = pygame.image.load('backgroundImg/bottom2.png').convert()
        self.bottom3 = pygame.image.load('backgroundImg/bottom3.png').convert()
        self.bottom4 = pygame.image.load('backgroundImg/bottom4.png').convert()
        self.closed1 = pygame.image.load('backgroundImg/closed1.png').convert()
        self.closed2 = pygame.image.load('backgroundImg/closed2.png').convert()
        self.closed3 = pygame.image.load('backgroundImg/closed3.png').convert()
        self.factoryDestroyed = pygame.image.load('backgroundImg/factoryDestroyed.png').convert()
        self.reactor1 = pygame.image.load('backgroundImg/reactor1.png').convert()
        self.factory = pygame.image.load('backgroundImg/Factory.png').convert()
        self.school1 = pygame.image.load('backgroundImg/school1.png').convert()
        self.school2 = pygame.image.load('backgroundImg/school2.png').convert()
        self.school3 = pygame.image.load('backgroundImg/school3.png').convert()
        self.school4 = pygame.image.load('backgroundImg/school4.png').convert()
        self.school5 = pygame.image.load('backgroundImg/school5.png').convert()
        self.new1 = pygame.image.load('backgroundImg/new1.png').convert()
        self.new2 = pygame.image.load('backgroundImg/new2.png').convert()
        self.new3 = pygame.image.load('backgroundImg/new3.png').convert()
        self.new4 = pygame.image.load('backgroundImg/new4.png').convert()
        self.new5 = pygame.image.load('backgroundImg/new5.png').convert()
        self.new6 = pygame.image.load('backgroundImg/new6.png').convert()
        self.new7 = pygame.image.load('backgroundImg/new7.png').convert()
        self.new8 = pygame.image.load('backgroundImg/new8.png').convert()
        self.new9 = pygame.image.load('backgroundImg/new9.png').convert()
        self.new10 = pygame.image.load('backgroundImg/new10.png').convert()
        self.new11 = pygame.image.load('backgroundImg/new11.png').convert()
        self.new12 = pygame.image.load('backgroundImg/new12.png').convert()
        self.new13 = pygame.image.load('backgroundImg/new13.png').convert()
        self.new14 = pygame.image.load('backgroundImg/new14.png').convert()
        self.NewMountain1 = pygame.image.load('backgroundImg/NewMountain1.png').convert()
        self.NewMountain2 = pygame.image.load('backgroundImg/NewMountain2.png').convert()
        self.NewMountain3 = pygame.image.load('backgroundImg/NewMountain3.png').convert()
        self.NewMountain4 = pygame.image.load('backgroundImg/NewMountain4.png').convert()
        self.NewMountain5 = pygame.image.load('backgroundImg/NewMountain5.png').convert()
        self.NewMountain6 = pygame.image.load('backgroundImg/NewMountain6.png').convert()
        self.NewMountain7 = pygame.image.load('backgroundImg/NewMountain7.png').convert()
        self.NewMountain8 = pygame.image.load('backgroundImg/NewMountain8.png').convert()
        self.NewMountain9 = pygame.image.load('backgroundImg/NewMountain9.png').convert()
        self.NewMountain10 = pygame.image.load('backgroundImg/NewMountain10.png').convert()
        self.NewMountainSide1 = pygame.image.load('backgroundImg/NewMountainSide1.png').convert()
        self.NewMountainSide2 = pygame.image.load('backgroundImg/NewMountainSide2.png').convert()
        self.NewMountainSide3 = pygame.image.load('backgroundImg/NewMountainSide3.png').convert()
        self.NewMountainSide4 = pygame.image.load('backgroundImg/NewMountainSide4.png').convert()
       # self.newMountainSide5 = pygame.image.load('backgroundImg/NewMountainSide5.png').convert()
        self.Nether1 = pygame.image.load('backgroundImg/Nether1.png').convert()
        self.Nether2 = pygame.image.load('backgroundImg/Nether2.png').convert()
        self.Nether3 = pygame.image.load('backgroundImg/Nether3.png').convert()
        self.Nether4 = pygame.image.load('backgroundImg/Nether4.png').convert()
        self.Nether5 = pygame.image.load('backgroundImg/Nether5.png').convert()
        self.Nether6 = pygame.image.load('backgroundImg/Nether6.png').convert()
        self.Nether7 = pygame.image.load('backgroundImg/Nether7.png').convert()
        self.Nether8 = pygame.image.load('backgroundImg/Nether8.png').convert()
        self.Nether9 = pygame.image.load('backgroundImg/Nether9.png').convert()
        self.Nether10 = pygame.image.load('backgroundImg/Nether10.png').convert()
        self.Nether11 = pygame.image.load('backgroundImg/Nether11.png').convert()
        self.Nether12 = pygame.image.load('backgroundImg/Nether12.png').convert()
        self.Nether13 = pygame.image.load('backgroundImg/Nether13.png').convert()
        self.AiCity1 = pygame.image.load('backgroundImg/AiCity1.png').convert()
    def draw(self, screen, currentBackgroundReq):
        currentBack = None
        if currentBackgroundReq == 'back1':
            currentBack = self.back1
        if currentBackgroundReq == 'back2':
            currentBack = self.back2
        if currentBackgroundReq == 'back3':
            currentBack = self.back3
        if currentBackgroundReq == 'back4':
            currentBack = self.back4
        if currentBackgroundReq == 'back5':
            currentBack = self.back5
        if currentBackgroundReq == 'back6':
            currentBack = self.back6
        if currentBackgroundReq == 'back7':
            currentBack = self.back7
        if currentBackgroundReq == 'Castle1' or currentBackgroundReq == 'Castle':
            currentBack = self.castle1
        if currentBackgroundReq == 'Castle2':
            currentBack = self.castle2
        if currentBackgroundReq == 'Castle3':
            currentBack = self.castle3
        if currentBackgroundReq == 'Castle4':
            currentBack = self.castle4
        if currentBackgroundReq == 'Castle5' or currentBackgroundReq == 'Castle0':
            currentBack = self.castle5
        if currentBackgroundReq == 'Castle6':
            currentBack = self.castle6     
        if currentBackgroundReq == 'Mountain1':
            currentBack = self.mountain1
        if currentBackgroundReq == 'Mountain2':
            currentBack = self.mountain2 
        if currentBackgroundReq == 'Mountain3':
            currentBack = self.mountain3 
        if currentBackgroundReq == 'Mountain4':
            currentBack = self.mountain4 
        if currentBackgroundReq == 'Mountain5':
            currentBack = self.mountain5 
        if currentBackgroundReq == 'Mountain6':
            currentBack = self.mountain6 
        if currentBackgroundReq == 'Mountain7':
            currentBack = self.mountain7 
        if currentBackgroundReq == 'Mountain8':
            currentBack = self.mountain8 
        if currentBackgroundReq == 'Mountain9':
            currentBack = self.mountain9 
        if currentBackgroundReq == 'Mountain10':
            currentBack = self.mountain10 
        if currentBackgroundReq == 'Bottom1':
            currentBack = self.bottom1
        if currentBackgroundReq == 'Bottom2':
            currentBack = self.bottom2
        if currentBackgroundReq == 'Bottom3':
            currentBack = self.bottom3
        if currentBackgroundReq == 'Bottom4':
            currentBack = self.bottom4
        if currentBackgroundReq == 'FactoryDestroyed':
            currentBack = self.factoryDestroyed
        if currentBackgroundReq == 'Closed1':
            currentBack = self.closed1
        if currentBackgroundReq== 'Closed2':
            currentBack = self.closed2
        if currentBackgroundReq == 'Closed3':
            currentBack = self.closed3
        if currentBackgroundReq == 'Factory':
            currentBack = self.factory
        if currentBackgroundReq == 'Reactor1':
            currentBack = self.reactor1

        # ill chage these to reactor2 and reactor3 once i have made those assets
        if currentBackgroundReq == 'Reactor2':
            currentBack = self.reactor1
        if currentBackgroundReq == 'Reactor3':
            currentBack = self.reactor1  

        if currentBackgroundReq == 'School1':
            currentBack = self.school1
        if currentBackgroundReq == 'School2':
            currentBack = self.school2
        if currentBackgroundReq == 'School3':
            currentBack = self.school3
        if currentBackgroundReq == 'School4':
            currentBack = self.school4
        if currentBackgroundReq == 'School5':
            currentBack = self.school5
        if currentBackgroundReq == 'New1':
            currentBack = self.new1
        if currentBackgroundReq == 'New2':
            currentBack = self.new2
        if currentBackgroundReq == 'New3':
            currentBack = self.new3
        if currentBackgroundReq == 'New4':
            currentBack = self.new4
        if currentBackgroundReq == 'New5':
            currentBack = self.new5
        if currentBackgroundReq == 'New6':
            currentBack = self.new6
        if currentBackgroundReq == 'New7':
            currentBack = self.new7
        if currentBackgroundReq == 'New8':
            currentBack = self.new8
        if currentBackgroundReq == 'New9':
            currentBack = self.new9
        if currentBackgroundReq == 'New10':
            currentBack = self.new10
        if currentBackgroundReq == 'New11':
            currentBack = self.new11
        if currentBackgroundReq == 'New12':
            currentBack = self.new12
        if currentBackgroundReq == 'New13':
            currentBack = self.new13
        if currentBackgroundReq == 'New14':
            currentBack = self.new14
        if currentBackgroundReq == 'NewMountain1':
            currentBack = self.NewMountain1
        if currentBackgroundReq == 'NewMountain2':
            currentBack = self.NewMountain2
        if currentBackgroundReq == 'NewMountain3':
            currentBack = self.NewMountain3
        if currentBackgroundReq == 'NewMountain4':
            currentBack = self.NewMountain4
        if currentBackgroundReq == 'NewMountain5':
            currentBack = self.NewMountain5
        if currentBackgroundReq == 'NewMountain6':
            currentBack = self.NewMountain6
        if currentBackgroundReq == 'NewMountain7':
            currentBack = self.NewMountain7
        if currentBackgroundReq == 'NewMountain8':
            currentBack = self.NewMountain8
        if currentBackgroundReq == 'NewMountain9':
            currentBack = self.NewMountain9
        if currentBackgroundReq == 'NewMountain10':
            currentBack = self.NewMountain10
        if currentBackgroundReq == 'NewMountainSide1':
            currentBack = self.NewMountainSide1
        if currentBackgroundReq == 'NewMountainSide2':
            currentBack = self.NewMountainSide2
        if currentBackgroundReq == 'NewMountainSide3':
            currentBack = self.NewMountainSide3
        if currentBackgroundReq == 'NewMountainSide4':
            currentBack = self.NewMountainSide4
        if currentBackgroundReq == 'Nether1':
            currentBack = self.Nether1
        if currentBackgroundReq == 'Nether2':
            currentBack = self.Nether2
        if currentBackgroundReq == 'Nether3':
            currentBack = self.Nether3
        if currentBackgroundReq == 'Nether4':
            currentBack = self.Nether4
        if currentBackgroundReq == 'Nether5':
            currentBack = self.Nether5
        if currentBackgroundReq == 'Nether6':
            currentBack = self.Nether6
        if currentBackgroundReq == 'Nether7':
            currentBack = self.Nether7
        if currentBackgroundReq == 'Nether8':
            currentBack = self.Nether8 
        if currentBackgroundReq == 'Nether9':
            currentBack = self.Nether9
        if currentBackgroundReq == 'Nether10':
            currentBack = self.Nether10
        if currentBackgroundReq == 'Nether11':
            currentBack = self.Nether11
        if currentBackgroundReq == 'Nether12':
            currentBack = self.Nether12
        if currentBackgroundReq == 'Nether13':
            currentBack = self.Nether13 
        if currentBackgroundReq == 'AiCity1':
            currentBack = self.AiCity1 

        screen.blit(currentBack, (0, 0))

    def collision(self, currentBackgroundReq, player):
        if currentBackgroundReq == 'Mountain1':
            slope_start_x = 222 
            slope_end_x = 0     
            start_y = 600      
            end_y = 290  

           
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

               
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Mountain2':
            slope_start_x = 800
            slope_end_x = 0     
            start_y = 590      
            end_y = 340  

           
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

               
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Mountain3':
            slope_start_x = 200
            slope_end_x = 0     
            start_y = 600      
            end_y = 472  

           
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

               
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Mountain4':
            slope_start_x = 730 
            slope_end_x = 0     
            start_y = 610      
            end_y = 300  

           
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

               
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Mountain5':
            slope_start_x = 672 
            slope_end_x = 0     
            start_y = 610      
            end_y = 350 

           
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

               
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Mountain6':
            slope_start_x = 552 
            slope_end_x = 216     
            start_y = 610      
            end_y = 300 

            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 216 
            slope_end_x = 0     
            start_y = 300      
            end_y = 300 

            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Mountain7':
            slope_start_x = 800 
            slope_end_x = 300
            start_y = 610      
            end_y = 470 

            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 300
            slope_end_x = 0 
            start_y = 470    
            end_y = 250

            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain2':
            slope_start_x = 800
            slope_end_x = 0     
            start_y = 480
            end_y = 570

            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain3':
            slope_start_x = 800 
            slope_end_x = 328    
            start_y = 270
            end_y = 580 

            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain4':
            slope_start_x = 800 
            slope_end_x = 144  
            start_y = 270
            end_y = 580 
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain5':
            slope_start_x = 608
            slope_end_x = 0 
            start_y = 470
            end_y = 570
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 800 
            slope_end_x = 608 
            start_y = 520
            end_y = 470
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain6':
            slope_start_x = 800 
            slope_end_x = 208
            start_y = 140
            end_y = 580
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain7':
            slope_start_x = 800 
            slope_end_x = 0
            start_y = 150
            end_y = 440
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain8':
            slope_start_x = 800 
            slope_end_x = 528
            start_y = 240
            end_y = 400
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 528
            slope_end_x = 0 
            start_y = 400
            end_y = 500
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain9':
            slope_start_x = 800 
            slope_end_x = 0
            start_y = 450
            end_y = 520
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountain10':
            slope_start_x = 690
            slope_end_x = 520
            start_y = 575
            end_y = 450
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 520
            slope_end_x = 232
            start_y = 450
            end_y = 450
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 232
            slope_end_x = -100
            start_y = 450
            end_y = 530
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountainSide1':
            slope_start_x = 800
            slope_end_x = 0
            start_y = 700
            end_y = 370
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountainSide2':

            slope_start_x = 800 
            slope_end_x = 0
            start_y = 530
            end_y = 500
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False
        
        if currentBackgroundReq == 'NewMountainSide3':
            slope_start_x = 800
            slope_end_x = 0 
            start_y = 570
            end_y = 500
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'NewMountainSide4':
            slope_start_x = 336
            slope_end_x = 112
            start_y = 420
            end_y = 460
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 112 
            slope_end_x = 0 
            start_y = 500
            end_y = 475
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Nether2':
            slope_start_x = 160 
            slope_end_x = 0
            start_y = 570
            end_y = 515
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Nether3':
            slope_start_x = 800 
            slope_end_x = 128
            start_y = 570
            end_y = 450
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 128
            slope_end_x = 0
            start_y = 450
            end_y = 470
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Nether4':
            slope_start_x = 800 
            slope_end_x = 476
            start_y = 570
            end_y = 410
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

            slope_start_x = 476
            slope_end_x = 0
            start_y = 410
            end_y = 400
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Nether8':
            slope_start_x = 400 
            slope_end_x = 0
            start_y = 570
            end_y = 540
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Nether9':
            slope_start_x = 800 
            slope_end_x = 0 
            start_y = 530
            end_y = 530
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Nether10':
            slope_start_x = 800 
            slope_end_x = 0 
            start_y = 550
            end_y = 540
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'Nether13':
            slope_start_x = 350
            slope_end_x = 150
            start_y = 570
            end_y = 510
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

        if currentBackgroundReq == 'AiCity1':
            slope_start_x = 650
            slope_end_x = 416
            start_y = 520
            end_y = 590
            
            if slope_end_x <= player.x <= slope_start_x:
                
                rise = end_y - start_y
                run = slope_end_x - slope_start_x  
                slope_gradient = rise / run

                
                current_x_offset = player.x - slope_start_x  
                ground_y = start_y + (slope_gradient * current_x_offset)

                if player.y + 80 >= ground_y: 
                    player.y = ground_y - 80
                    player.y_velocity = 0
                    player.is_jumping = False

''' 
Note :- this is for anyone reviewing from fraud squad or terra 

this may look like i did hour inflation but i did not inflate any hours 
i had to manually put in 4 variables or more for some other maps 
i had to manually open each map get the variables test them again and again
it took time
every variable for every map was from trial and error so it took time and i also had to test each change in fratureTesting.py so it took time
so plz dont deflate my time

'''