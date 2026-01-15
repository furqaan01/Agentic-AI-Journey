from crewai import Task

def customtools(read,count):
    task1=Task(
        description="Read the file located at 'myfile.txt' using the read_file tool.",
        agent=read,
        expected_output="Text from the file uplaoded"
    )
    task2=Task(
        description="Count total number of words",
        agent=count,
        expected_output="integer value for total number of words"

    )
    return [task1,task2]