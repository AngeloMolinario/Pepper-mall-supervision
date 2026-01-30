import json
import argparse
import io
import csv

def process_json_to_csv(json_file_path):
    try:
        with open(json_file_path, "r") as json_file:
            data = json.load(json_file)
        
        output = io.StringIO()  # Utilizza un buffer in memoria
        writer = csv.writer(output)
        
        # Intestazione CSV
        writer.writerow([
            "Numero_Gruppo", "Posizione_in_classifica",
            "Cognome_Nome_Membro1", "Cognome_Nome_Membro2", 
            "Cognome_Nome_Membro3", "Cognome_Nome_Membro4", "AFS"
        ])
        
        # Elaborazione dei dati
        for i in range(len(data["Group ID"])):
            group_id = data["Group ID"][str(i)]
            position = data["ranking_position"][str(i)] if data["ranking_position"][str(i)] is not None else "Non classificato"
            members = data["group_members"][str(i)] or ["", "", "", ""]
            while len(members) < 4:  # Per i gruppi da 3
                members.append("")
            afs = data["AFS"][str(i)]
            
            writer.writerow([group_id, position] + members + [f"{afs:.3f}"])
        
        # Restituisce il CSV come stringa
        return output.getvalue()
    except Exception as e:
        return f"Errore: {str(e)}"

def total_number(data, argument, value):
    """Count items into data that respect the condition item[arguments]==value"""
    return sum(int(item[argument]==value) for item in data)

def total_number_datas(data, arguments, values):
    total= 0
    ids= []
    for item in data:
        if all(item[arg]==val for arg, val in zip(arguments, values)):
            total+= 1
            ids.append(item['id'])
    return total, ids

def generate_male_female_datas(data):
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat'], ['male', True])
    male_hat= f"Il numero totale di uomini con cappello è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'bag'], ['male', True])
    male_bag= f"Il numero totale di uomini con borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat'], ['male', False])
    male_noHat= f"Il numero totale di uomini senza cappello è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'bag'], ['male', False])
    male_noBag= f"Il numero totale di uomini senza borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat', 'bag'], ['male', True, True])
    male_hat_bag= f"Il numero totale di uomini con cappello e borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat', 'bag'], ['male', False, True])
    male_noHat_bag= f"Il numero totale di uomini senza cappello ma con borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat', 'bag'], ['male', True, False])
    male_hat_noBag= f"Il numero totale di uomini con cappello ma senza borsa borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat', 'bag'], ['male', False, False])
    male_noHat_noBag= f"Il numero totale di uomini senza cappello e senza borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    
    male_infos= male_hat+"\n"+ \
                male_bag+"\n"+ \
                male_noHat+"\n"+ \
                male_noBag+"\n"+ \
                male_hat_bag+"\n"+ \
                male_noHat_bag+"\n"+ \
                male_hat_noBag+"\n"+ \
                male_noHat_noBag
    
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat'], ['female', True])
    female_hat= f"Il numero totale di donne con cappello è {aux_total}{'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'bag'], ['female', True])
    female_bag= f"Il numero totale di donne con borsa è {aux_total}{'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat'], ['female', False])
    female_noHat= f"Il numero totale di donne senza cappello è {aux_total}{'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'bag'], ['female', False])
    female_noBag= f"Il numero totale di donne senza borsa è {aux_total}{'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat', 'bag'], ['female', True, True])
    female_hat_bag= f"Il numero totale di donne con cappello e borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat', 'bag'], ['female', False, True])
    female_noHat_bag= f"Il numero totale di donne senza cappello ma con borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat', 'bag'], ['female', True, False])
    female_hat_noBag= f"Il numero totale di donne con cappello ma senza borsa borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    aux_total, aux_ids= total_number_datas(data['people'], ['gender', 'hat', 'bag'], ['female', False, False])
    female_noHat_noBag= f"Il numero totale di donne senza cappello e senza borsa è {aux_total} {'.' if aux_total==0 else 'e sono gli IDs: {}.'.format(', '.join(map(str, aux_ids)))}"
    
    female_infos= female_hat+"\n"+ \
                  female_bag+"\n"+ \
                  female_noHat+"\n"+ \
                  female_noBag+"\n"+ \
                  female_hat_bag+"\n"+ \
                  female_noHat_bag+"\n"+ \
                  female_hat_noBag+"\n"+ \
                  female_noHat_noBag
    
    return male_infos, female_infos

def person_sentence(id, gender, hat, bag, trajectory):
    pronoumns= "lui" if gender=='male' else "lei"
    article= "un" if gender=='male' else "una"
    gender_type= "uomo" if gender=='male' else "donna"
    hat_presence= "ha" if hat else "non ha"
    bag_presence= "ha" if bag else "non ha"
    
    # sentence_1= f"The person with ID {id} has a {gender} gender, {pronoumns} {hat_presence} the hat and {pronoumns} {bag_presence} the bag."
    sentence_1= f"La persona con ID {id} è {article} {gender_type}, {pronoumns} {hat_presence} il cappello e {pronoumns} {bag_presence} la borsa."
    
    if len(trajectory)==0:
        sentence_2= f"La person con ID {id} non ha passato alcuna linea."
    else:
        sentence_2= f"La persona con ID {id} ha passato le linee in questo ordine: {trajectory[0]}"
        for index in range(1, len(trajectory)):
            sentence_2+= f", {trajectory[index]}"
        sentence_2+= "."
    
    return sentence_1+" "+sentence_2

def line_sentence(line_number, data):
    sentence= ""
    people_traj= []
    
    for person in data['people']:
        if line_number in person['trajectory']:
            people_traj.append(person['id'])
    
    if len(people_traj)==0:
        sentence+= f"Nessuno ha passato la linea {line_number}."
    else:
        sentence+= f"Le persone che hanno passato la linea {line_number} hanno IDs: {people_traj[0]}"
        for index in range(1, len(people_traj)):
            sentence+= f", {people_traj[index]}"
        sentence+= "."
    return sentence

def import_json(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

def generate_output(file_path):
    data= import_json(file_path)
    
    person_sentences= ""
    total_trajectories= set()
    for person in data['people']:
        id= person['id']
        gender= person['gender']
        hat= person['hat']
        bag= person['bag']
        trajectory= person['trajectory']
        
        for item in trajectory:
            total_trajectories.add(item)
        
        person_sentences+= person_sentence(id, gender, hat, bag, trajectory)+"\n"
    total_trajectories= list(total_trajectories)
        
    total_people_sentence= f"Il numero totale di persone è {len(data['people'])}."
    gender_people_sentence= f"Il numero di uomini è {total_number(data['people'], 'gender', 'male')} e il numero di donne è {total_number(data['people'], 'gender', 'female')}."
    bag_people_sentence= f"Il numero totale di persone con la borsa è {total_number(data['people'], 'bag', True)} e senza borsa è {total_number(data['people'], 'bag', False)}."
    hat_people_sentence= f"Il numero totale di persone con il cappello è {total_number(data['people'], 'hat', True)} e senza cappello è {total_number(data['people'], 'hat', False)}."    
    male_infos, female_infos= generate_male_female_datas(data)
    
    line_sentences = line_sentence(total_trajectories[0], data)
    for index in range(1, len(total_trajectories)):
            line_sentences+= "\n"+line_sentence(total_trajectories[index], data)
    
    result= "INFORMAZIONI SULLE PERSONE NEL CENTRO COMMERCIALE:\n" + \
            total_people_sentence + "\n" + \
            gender_people_sentence + "\n" + \
            hat_people_sentence + "\n" + \
            bag_people_sentence + "\n" + \
            "LE INFORMAZIONI COMPLESSIVE SUGLI UOMINI SONO:\n" + \
            male_infos + "\n" + \
            "LE INFORMAZIONI COMPLESSIVE SULLE DONNE SONO:\n" + \
            female_infos + "\n" + \
            "PER OGNUNA DELLE PERSONE INOLTRE SAI ANCHE CHE:\n" + \
            person_sentences + "\n" \
            "INFORMAZIONI SUL CONTEST MIVIA 2025:"

    
    return(result)
