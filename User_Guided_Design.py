
import rhinoscriptsyntax as rs
import random
from System.Drawing import Color
import itertools


#Create The Colors
Private_mass_color = Color.FromArgb(71,124,158)
Semi_private_mass_color = Color.FromArgb(142,153,174)
Public_mass_color = Color.FromArgb(81,83,80)
Service_mass_color = Color.FromArgb(237,106,91)
Entry_Portico_mass_color = Color.FromArgb(170,219,221)
Corridor_mass_color = Color.FromArgb(249,159,35)


#Initial Voxel
voxel_length = 1
initial_voxel = rs.AddBox([(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)])


#Create Voxel objects for different programatic use
Private_voxel = rs.CopyObject(initial_voxel)
Semi_private_voxel = rs.CopyObject(initial_voxel)
Public_voxel = rs.CopyObject(initial_voxel)
Service_voxel = rs.CopyObject(initial_voxel)
Entry_Portico_voxel = rs.CopyObject(initial_voxel)
Corridor_voxel = rs.CopyObject(initial_voxel)


#Assign the color to the corresponding voxel type
Private_voxel_color = rs.ObjectColor(Private_voxel,Private_mass_color)
Semi_private_voxel_color = rs.ObjectColor(Semi_private_voxel,Semi_private_mass_color)
Public_mass_voxel_color = rs.ObjectColor(Public_voxel,Public_mass_color)
Service_mass_voxel_color = rs.ObjectColor(Service_voxel,Service_mass_color)
Entry_Portico_voxel_color = rs.ObjectColor(Entry_Portico_voxel,Entry_Portico_mass_color)
Corridor_mass_voxel_color = rs.ObjectColor(Corridor_voxel,Corridor_mass_color)

#Input_prameters
Private_mass_params = [18,16,9]
Semi_private_mass_params = [11,13,6]
Public_mass_params = [13,14,6]
Service_mass_params = [6,10,6]


# Define function for getting the array coordinates

def voxel_array(local_Origin,parameters):
    voxel_id = []
    for i in range(local_Origin[0],parameters[0],voxel_length):
        for j in range(local_Origin[1],parameters[1],voxel_length):
            for k in range(local_Origin[2],parameters[2],voxel_length):
                voxel_coord = (i,j,k)
                voxel_id.append (voxel_coord)
    return voxel_id
    

# Define function for copying the voxels to the coordinates

def add_voxels(key_name, voxel_name):
    current_Object = []
    array_points = main_Dictionary[key_name]
    for point in array_points:
         copied_Object = rs.CopyObject(voxel_name, point)
         current_Object.append (copied_Object)
    return current_Object


local_Origin = (0,0,0)
main_Dictionary = {}
main_Dictionary ['Private_mass_key1'] = voxel_array (local_Origin, parameters = Private_mass_params)
Private_mass = add_voxels(key_name = 'Private_mass_key1', voxel_name = Private_voxel)


last_key = list(main_Dictionary.keys())[-1]
last_value = main_Dictionary[last_key]



def three_Corners (dictionary_key_of_the_mother_mass):
    min_x = min(key[0] for key in dictionary_key_of_the_mother_mass)
    max_x = max(key[0] for key in dictionary_key_of_the_mother_mass)
    min_y = min(key[1] for key in dictionary_key_of_the_mother_mass)
    max_y = max(key[1] for key in dictionary_key_of_the_mother_mass)
    min_z = min(key[2] for key in dictionary_key_of_the_mother_mass)
    max_z = max(key[2] for key in dictionary_key_of_the_mother_mass)
    # Three corners
    corners = [
        (min_x, min_y, min_z),
        (min_x, max_y, min_z),
        (max_x, min_y, min_z),
        
    ]
    return corners



def find_local_Origin (dictionary_key_of_the_mother_mass, params_of_mass_to_add, selected_orientation_by_user):
    corner_Coordinates = three_Corners (dictionary_key_of_the_mother_mass)
    local_origin = None
    if selected_orientation_by_user == 'East':
        local_origin = ((corner_Coordinates[2][0]+1),(corner_Coordinates[2][1]), (corner_Coordinates[2][2]))
    elif selected_orientation_by_user == 'North':
        local_origin = ((corner_Coordinates[1][0]),(corner_Coordinates[1][1]+1),(corner_Coordinates[1][2]))
    elif selected_orientation_by_user == 'West':
        local_origin = ((corner_Coordinates[0][0] - params_of_mass_to_add [1]),(corner_Coordinates[0][1]),(corner_Coordinates[0][2]))
    elif selected_orientation_by_user == 'South':
        local_origin = ((corner_Coordinates[0][0]),(corner_Coordinates[0][1] - params_of_mass_to_add [1]),(corner_Coordinates[0][2]))
    return local_origin

def generate_dictionary_Key (dictionary_key_of_the_mother_mass, params_of_mass_to_add, selected_orientation_by_user):
    
    identified_local_Origin = find_local_Origin (dictionary_key_of_the_mother_mass, params_of_mass_to_add, selected_orientation_by_user)
    print (identified_local_Origin)
    parameters = None
    if selected_orientation_by_user in  ['North','South']:
        parameters = ((identified_local_Origin [0]+params_of_mass_to_add [0]),(identified_local_Origin [1]+params_of_mass_to_add [1]),(identified_local_Origin [2]+params_of_mass_to_add [2]))
    elif selected_orientation_by_user in  ['East','West']:
        parameters = ((identified_local_Origin [0]+params_of_mass_to_add [1]),(identified_local_Origin [1]+params_of_mass_to_add [0]),(identified_local_Origin [2]+params_of_mass_to_add [2]))
    mass_key = voxel_array (identified_local_Origin, parameters)
    return mass_key
    

#orientation
def orientation_Options (Orientation_list, mass_to_add):
    last_response = Orientation_list [-1]
    last_two_responses = None
    Options = None 
    if mass_to_add == 'Public_mass':
        if last_response == 'North':
            Options = 'North/East/West'
        elif last_response == 'East':
            Options = 'North/South/East'
        elif last_response == 'West':
            Options = 'North/West/South'
        elif last_response == 'South':
            Options = 'South/East/West'
    elif mass_to_add == 'Service_mass':
        last_two_responses = Orientation_list[-2:]
        if last_two_responses == ['East', 'South']:
            Options = 'East/North'
        elif last_two_responses == ['East', 'East']:
            Options = 'North/South'
        elif last_two_responses == ['East', 'North']:
            Options = 'East/South'
        elif last_two_responses == ['South', 'South']:
            Options = 'West/East'
        elif last_two_responses == ['South', 'West']:
            Options = 'East/South'
        elif last_two_responses ==['South', 'East']:
            Options = 'West/South'
        elif last_two_responses == ['West', 'South']:
            Options = 'West/North'
        elif last_two_responses == ['West', 'West']:
            Options = 'North/South'
        elif last_two_responses == ['West', 'North']:
            Options = 'West/South'
        elif last_two_responses == ['North', 'East']:
            Options = 'West/North'
        elif last_two_responses == ['North', 'West']:
            Options = 'North/East'
        elif last_two_responses == ['North', 'North']:
            Options = 'West/East'
    return Options
    
#add_Semi_private_mass
Orientation_list = []
selected_orientation_by_user_1 = rs.GetString('This rule is adding a Semi-Private mass in any three sides of the Private mass.To which side of the private mass, you want to add the Semi-private mass? North/East/West')
Orientation_list.append (selected_orientation_by_user_1)
main_Dictionary ['Semi_private_mass_key1'] = generate_dictionary_Key (main_Dictionary ['Private_mass_key1'],Semi_private_mass_params,selected_orientation_by_user_1)
Semi_private_mass = add_voxels (key_name = 'Semi_private_mass_key1',voxel_name = Semi_private_voxel)   


#add_Public_mass
orientation_Option = orientation_Options (Orientation_list, 'Public_mass')
selected_orientation_by_user_2 = rs.GetString ('This rule is adding a Public mass in any three sides of the Semi-Private mass.To which side of the Semi-private mass, you want to add the Public mass? {}'.format(orientation_Option))
Orientation_list.append (selected_orientation_by_user_2)
main_Dictionary ['Public_mass_key1'] = generate_dictionary_Key (main_Dictionary ['Semi_private_mass_key1'],Public_mass_params,selected_orientation_by_user_2)
Public_mass = add_voxels (key_name = 'Public_mass_key1',voxel_name = Public_voxel)



#add_Service_mass
orientation_Option = orientation_Options (Orientation_list, 'Service_mass')
selected_orientation_by_user_3 = rs.GetString ('This rule is adding a Service mass in any two sides of the Semi-Private mass.To which side of the Semi-private mass, you want to add the Public mass? {}'.format(orientation_Option))
Orientation_list.append (selected_orientation_by_user_3)
main_Dictionary ['Service_mass_key1'] = generate_dictionary_Key (main_Dictionary ['Semi_private_mass_key1'],Service_mass_params,selected_orientation_by_user_3)
Service_mass = add_voxels (key_name = 'Service_mass_key1',voxel_name = Service_voxel) 


#Add Courtyards
def get_matching_indices(mother_mass_key, coords_of_mass_to_subtract):
    matching_indices = []
    for point in coords_of_mass_to_subtract:
        if point in main_Dictionary [mother_mass_key]:
            index = main_Dictionary [mother_mass_key].index(point)
            matching_indices.append(index)
    return matching_indices

def get_courtyard_origin_and_params (length_of_court, width_of_court, mother_mass_key, mother_mass_params,selected_orientation_by_user):
    mass_corners = three_Corners (main_Dictionary [mother_mass_key])
    court_origin = None
    if selected_orientation_by_user in ['North', 'South']:
        if mother_mass_key == 'Private_mass_key1':
            court_origin = ((mass_corners[0][0]+4),(mass_corners [0][1]+3),(mass_corners [0][2]))
        elif mother_mass_key == 'Semi_private_mass_key1':
            court_origin = ((mass_corners[0][0]+2), (mass_corners [0][1]+0),(mass_corners [0][2])) 
        elif mother_mass_key ==  'Public_mass_key1':
            court_origin = ((mass_corners[0][0]+3),(mass_corners [0][1]+2),(mass_corners [0][2]))
        elif mother_mass_key ==  'Service_mass_key1':
            court_origin = ((mass_corners[0][0]+1),(mass_corners [0][1]+ 2),(mass_corners [0][2]))
    elif selected_orientation_by_user in ['East', 'West']:
        if mother_mass_key == 'Private_mass_key1':
            court_origin = ((mass_corners[0][0]+3),(mass_corners [0][1]+4),(mass_corners [0][2]))
        elif mother_mass_key == 'Semi_private_mass_key1':
            court_origin = ((mass_corners[0][0]), (mass_corners [0][1]+2),(mass_corners [0][2])) 
        elif mother_mass_key ==  'Public_mass_key1':
            court_origin = ((mass_corners[0][0]+2),(mass_corners [0][1]+3),(mass_corners [0][2]))
        elif mother_mass_key ==  'Service_mass_key1':
            court_origin = ((mass_corners[0][0]+2),(mass_corners [0][1]+ 1),(mass_corners [0][2]))
    court_parameters = None
    if selected_orientation_by_user in ['North', 'South']:
        court_parameters = [(court_origin[0]+length_of_court),(court_origin[1]+width_of_court), (mother_mass_params[2])]
    elif selected_orientation_by_user in ['East', 'West']:
        court_parameters = [(court_origin[0]+ width_of_court),(court_origin[1]+ length_of_court), (mother_mass_params[2])]
    return court_origin, court_parameters

def add_Courtyards (length_of_court, width_of_court, mother_mass_key, mother_mass_params, mass_name, selected_orientation_by_user):
    court_details = get_courtyard_origin_and_params (length_of_court, width_of_court, mother_mass_key, mother_mass_params,selected_orientation_by_user)
    court_coords = voxel_array (court_details [0], parameters = court_details [1])
    index_to_delete = get_matching_indices(mother_mass_key,court_coords)
    for index in sorted(index_to_delete, reverse=True):
        rs.DeleteObjects (mass_name[index])


#Adding Private Court
length_of_private_court = rs.GetInteger('This rule is adding a courtyard to the Private court. What will be the length of the private court (8/9/10)?')
width_of_private_court = rs.GetInteger('What will be the width of the private court (7/8/9)?')
add_Courtyards (length_of_private_court,width_of_private_court,'Private_mass_key1',Private_mass_params, Private_mass, 'South')

#Adding Semi-private Court
length_of_semi_private_court = rs.GetInteger('This rule is adding a courtyard to the Semi-private court. What will be the length of the Semi-private court (4/5/6)?')
width_of_semi_private_court = rs.GetInteger('What will be the width of the Semi-private court (5/6/7)?')
add_Courtyards (length_of_semi_private_court, width_of_semi_private_court, 'Semi_private_mass_key1',Semi_private_mass_params, Semi_private_mass, selected_orientation_by_user_1)

#Adding Public Court
length_of_public_court = rs.GetInteger('This rule is adding a courtyard to the public court. What will be the length of the Public court (6/7/8)?')
width_of_public_court = rs.GetInteger('What will be the width of the Public court (5/6/7)?')
add_Courtyards (length_of_public_court, width_of_public_court, 'Public_mass_key1',Public_mass_params, Public_mass, selected_orientation_by_user_2)

#Adding Service Court
length_of_service_court = 4
width_of_service_court = rs.GetInteger('This rule is adding a courtyard to the service mass. What will be the width of the Service court (4/5/6)?')
add_Courtyards (length_of_service_court, width_of_service_court, 'Service_mass_key1',Service_mass_params, Service_mass,selected_orientation_by_user_3)

#Corridors
def get_corridor_Keys (length_of_court, width_of_court, mother_mass_key, mother_mass_params,selected_orientation_by_user):
    court_details = get_courtyard_origin_and_params (length_of_court, width_of_court, mother_mass_key, mother_mass_params,selected_orientation_by_user)
    court_origin_offset = ((court_details[0][0]+1), (court_details[0][1]+1),(court_details[0][2]))
    court_param_offset = [(court_details[1][0]-1) , (court_details[1][1]-1),(court_details[1][2])]
    corridor_coords = voxel_array (court_details[0],court_details[1])
    corridor_offset_coords = voxel_array (court_origin_offset,court_param_offset)
    corridor_key = list (set(corridor_coords) - set (corridor_offset_coords))
    return corridor_key
    
    
#Add corridor to private mass

selected_decision_of_user_1 = rs.GetString ('This rule is adding a corridor around the private courtyard. Do you want to add the corridor? Yes/No')
Private_corridor = None
if selected_decision_of_user_1 == 'Yes':
    main_Dictionary ['Private_corridor_key1']= get_corridor_Keys (length_of_private_court,width_of_private_court,'Private_mass_key1',Private_mass_params, 'South')
    Private_corridor = add_voxels ('Private_corridor_key1', Corridor_voxel)
else: 
    pass

#Add corridor to Semi-private mass

selected_decision_of_user_2 = rs.GetString ('This rule is adding a corridor around the semi-private courtyard. Do you want to add the corridor? Yes/No')
Semi_Private_corridor = None
if selected_decision_of_user_2 == 'Yes':
    main_Dictionary ['Semi_private_corridor_key1']= get_corridor_Keys (length_of_semi_private_court,width_of_semi_private_court,'Semi_private_mass_key1',Semi_private_mass_params,selected_orientation_by_user_1 )
    Semi_Private_corridor = add_voxels ('Semi_private_corridor_key1', Corridor_voxel)
else: 
    pass
    
#Add corridor to Public mass

selected_decision_of_user_3 = rs.GetString ('This rule is adding a corridor around the public courtyard. Do you want to add the corridor? Yes/No')
Public_corridor = None
if selected_decision_of_user_3 == 'Yes':
    main_Dictionary ['Public_corridor_key1']= get_corridor_Keys (length_of_public_court,width_of_public_court,'Public_mass_key1',Public_mass_params,selected_orientation_by_user_2 )
    Public_corridor = add_voxels ('Public_corridor_key1', Corridor_voxel)
else: 
    pass

#Add corridor to Service mass

selected_decision_of_user_4 = rs.GetString ('This rule is adding a corridor in the service courtyard. Do you want to add the corridor? Yes/No')
Service_corridor = None
service_corridor_origin = None
service_corridor_parameters = None

if selected_decision_of_user_4 == 'Yes':
    service_court_details = get_courtyard_origin_and_params (length_of_service_court, width_of_service_court,'Service_mass_key1',Service_mass_params,selected_orientation_by_user_3)
    service_corridor_coords = voxel_array (service_court_details[0],service_court_details[1])
    service_corridor_params = None
    if selected_orientation_by_user_3 in ['North', 'South']:
        service_corridor_params = [(service_court_details[1][0]),(service_court_details[1][1] - 1),Service_mass_params [2]]
    elif selected_orientation_by_user_3 in ['East', 'West']:
        service_corridor_params = [(service_court_details[1][0]-1),(service_court_details[1][1]),Service_mass_params [2]]
    service_corridor_coords_offset = voxel_array (service_court_details[0],service_corridor_params)
    main_Dictionary ['Service_corridor_key1'] = list((set(service_corridor_coords)) - (set( service_corridor_coords_offset)))
    Service_corridor = add_voxels ('Service_corridor_key1', Corridor_voxel)
    
else:
    pass

#3D mass modifications
#Generate Options for creating voids


def orientation_options_for_Void (Orientation_list):
    options_for_Void = None
    if Orientation_list[0] == 'East':
        options_for_Void = 'North/West'
    elif Orientation_list[0] == 'North':
        options_for_Void = 'East/West'
    elif Orientation_list[0] == 'West':
        options_for_Void = 'North/West'
    return options_for_Void
        
orientation_option_Void = orientation_options_for_Void(Orientation_list)
selected_orientation_by_user_4 = rs.GetString ('This rule is adding a void in one side of the Private mass (Blue).On which side of the Private mass(Blue) the void will be added?{}'.format(orientation_option_Void))
Orientation_list.append (selected_orientation_by_user_4)
origin_for_Void = None
Private_court_origin = (4,3,0)
Private_court_params = [length_of_private_court,width_of_private_court,1]
Private_court_coords = voxel_array (Private_court_origin,Private_court_params)
main_Dictionary ['Private_mass_key_after_adding_courtyard']= list (set(main_Dictionary ['Private_mass_key1']) - set (Private_court_coords))

if selected_orientation_by_user_4 == 'North':
    origin_for_Void = (4, ((3 + width_of_private_court) - 1),4)
    void_params = ((4 + length_of_private_court),Private_mass_params[1],Private_mass_params [2])
    void_coords = voxel_array (origin_for_Void, void_params)
    index_to_delete = get_matching_indices ('Private_corridor_key1',void_coords)
    for index in sorted(index_to_delete, reverse=True):
        rs.DeleteObjects (Private_corridor[index])
    index_to_delete = get_matching_indices ('Private_mass_key1',void_coords)
    for index in sorted(index_to_delete, reverse=True):
        rs.DeleteObjects (Private_mass[index])
else:
    pass

#Readjust Corridors:
readjusted_corridor_origin_1 = origin_for_Void
readjusted_corridor_origin_2 = ( (origin_for_Void [0]+ length_of_private_court - 1),origin_for_Void [1],origin_for_Void [2])
readjusted_corridor_params_1 = [origin_for_Void [0]+1,Private_mass_params[1],Private_mass_params[2]]
readjusted_corridor_params_2 = [(origin_for_Void [0]+length_of_private_court),Private_mass_params[1],Private_mass_params[2]]
main_Dictionary ['Private_mass_corridor_key2'] = voxel_array (readjusted_corridor_origin_1,readjusted_corridor_params_1)
main_Dictionary ['Private_mass_corridor_key3'] = voxel_array (readjusted_corridor_origin_2,readjusted_corridor_params_2)
readjusted_corridor_1 = add_voxels ('Private_mass_corridor_key2', Corridor_voxel)
readjusted_corridor_1 = add_voxels ('Private_mass_corridor_key3', Corridor_voxel)


def orientation_option_Vertical_Extension (selected_orientation_by_user_4):
    orientation_option_Vertical_Ex = None
    if selected_orientation_by_user_4 == 'North':
        orientation_option_Vertical_Ex = 'East/West'
    elif selected_orientation_by_user_4 == 'East':
        orientation_option_Vertical_Ex = 'North/West'
    elif selected_orientation_by_user_4 == 'West':
        orientation_option_Vertical_Ex = 'North/East'
    return orientation_option_Vertical_Ex
    
options_for_V_Ex = orientation_option_Vertical_Extension (selected_orientation_by_user_4)
selected_orientation_by_user_5= rs.GetString ('This rule adds a vertical extension of Private mass (Blue)in any 3 sides of the Private mass.Here, more bedrooms could be added.On which side of the Private mass the extension will be added? {}'.format (options_for_V_Ex))
vertical_Extension_mass = None
if selected_orientation_by_user_5 == 'East':
    origin_of_array = ((4+length_of_private_court),3,5)
    array_params = [Private_mass_params[0],Private_mass_params[1],Private_mass_params[2]+4]
    main_Dictionary['vertical_Extension_mass_key1'] = voxel_array (origin_of_array,array_params)
    vertical_Extension_mass = add_voxels ('vertical_Extension_mass_key1', Private_voxel)
else:
    pass