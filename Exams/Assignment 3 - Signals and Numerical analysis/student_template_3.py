"""
CULMINATING ASSIGNMENT 3: Musical Note Detection

Create a program which detects the note being played from the given audio file based on its frequency.
It is up to you to employ an appropriate methodology to process the audio signal and detect the note.
The relevant data file is named "Guitar-note-1.wav" and is located in data > musical-notes.
In the same directory, we also provide a reference for the corresponding frequencies of each note.

Your code needs to be successful as well as sufficiently commented/documented to receive full credit.
We have provided a possible method for converting the .wav file to usable data below.
All file paths need to be relative and execute from this file's directory;
the Visual Studio Code setting "Python > Terminal: Execute in File Dir" 
must be enabled in File > Preferences > Settings.

Se Canvas for additional requirements.
"""

"""
Task 1: 
Create a plot of the audio signal over time for its entire duration. For all graphs, include appropriate labels,
titles, and legends. Include this plot as generated for Guitar-note-1 in your report.

Task 2: 
Develop a signal processing methodology appropriate for this problem. Create another
plot(s) showing only a few periods of interest (relevant to the waveform of the musical note being played) of the 
original signal as well as your processed signal. For all graphs, include appropriate labels, titles, and legends. 
You may supplement this with more than one plot if you believe that is appropriate. Include this plot(s) as generated 
for Guitar-note-1 in your report.

Task 3: 
Employ an appropriate signal detection methodology to identify the note being played 
(i.e., 'A1', 'A#1', 'B1', 'C1', ... 'F7', 'F#7', G7, 'G#7', etc.) based on the signal's main frequency; 
each note corresponds to a specific frequency, such as 'C3', which is 131 Hz. 
A supplementary file
note-frequencies-reference.csv for each note and its corresponding frequency has been added to the repository 
for you to reference. 

Your code must be able to accurately determine the note for any of the given audio files 
without alteration. 

Apply your code to all five recordings and include in your report a table showing the file name, 
detected frequency (Hz), and corresponding musical note for each recording.

"""

##### Import #####

import scipy as sp
from scipy.io import wavfile
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
import pandas as pd

##################
##### Task 1 #####
##################

### Generate plot of the guitar note

# Distiguish guitar notes using file names

note_1 = '../../data/musical-notes/Guitar-note-1.wav'
note_2 = '../../data/musical-notes/Guitar-note-2.wav'
note_3 = '../../data/musical-notes/Guitar-note-3.wav'
note_4 = '../../data/musical-notes/Guitar-note-4.wav'
note_5 = '../../data/musical-notes/Guitar-note-5.wav'

##########################
##### FOR DR. WILCOX #####
##########################
# Use this to change the note in the plot, change the number at the end of the variable
test_note = note_1

# Read the .wav files, translate to numpy array 
sample_rate, note_data = wavfile.read(test_note)

# With these two data points, we can find the time to develope the x axis, 
# and the y which is the amplitude of the sound

# To find the time, we find the number of points and multiply that by the inverse of the sample rate
data_length = len(note_data)
recording_time = data_length / sample_rate

# Pulls out the name of the file from the string
name_of_file = test_note[-10:-4]

### Plot the sound data

# Create the x and y axes
x = np.linspace(0, recording_time, data_length)
y = note_data

# Plot the all sound data
fig, ax = plt.subplots()
ax.plot(x, y, color = 'black', linewidth = 0.03)

# Labels for axes and Title of graph
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude ()")
plt.title(f"Audio Signal of {name_of_file}" )

# We want 5 evenly spaced ticks on the X-axis
ax.xaxis.set_major_locator(plt.MaxNLocator(nbins=5))

# We also want 5 evenly spaced ticks on the Y-axis
ax.yaxis.set_major_locator(plt.MaxNLocator(nbins=5))

plt.show()

##################
##### Task 2 #####
##################

### Plot a few periods of the sound data

# It makes most sense to use the max as the beggining of the graph since that is when the note
# is played. The sound is drawn out after a few miliseconds.


# Finding the position of the maximum in the amplitude array
maximum_amplitude_position = np.argmax(note_data)

# We want to use the set up the zoomed in section of the plot by creating a partial amount of the 
# orriginal x values. We will use the maximimum as the beggining of the code.
x_partial = np.linspace(maximum_amplitude_position, maximum_amplitude_position + 999, 1000)
x_partial = x_partial.astype(int)       # Converts the vlaues in the x axis to integers to be used as an index

# Convert sample indices to time in seconds
x_partial_time = x_partial / sample_rate

# Provides the y values for the input of x partial values
y_partial = note_data[x_partial]

# The standard deviation needs to be calculated for providing a minimum heigh for the peaks
std = np.std(np.abs(y_partial))

# Use scipy function to find the peaks of the data
peak_locations, _ = find_peaks(-y_partial, height = (std * 2))

# Plot the total data and the peaks
fig, ax = plt.subplots()
ax.plot(x_partial_time, y_partial, color = 'black', linewidth = 0.3)
ax.scatter(x_partial_time[peak_locations], y_partial[peak_locations], label = 'peaks', marker='o', color='blue')

# Labels for axes and Title of graph
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude ()")
plt.title(f"Audio Signal of {name_of_file}")

# We want 5 evenly spaced ticks on the X-axis
ax.xaxis.set_major_locator(plt.MaxNLocator(nbins=5))

# We also want 5 evenly spaced ticks on the Y-axis
ax.yaxis.set_major_locator(plt.MaxNLocator(nbins=5))

plt.show()

##################
##### Task 3 #####
##################

# The goal now is to determine the frequency of the note, which should be the average distance betweent the
# peaks.

# It makes most sense to use a funciton, so that we can include the other file names

def listen(test_note):

    # Reads the .wav files
    sample_rate, note_data = wavfile.read(test_note)

    # With these two data points, we can find the time to develope the x axis, 
    # and the y which is the amplitude of the sound

    # We want to use the name of the file to distinguish the guitar note
    name_of_the_file = test_note[-10:-4]

    # To find the time, we find the number of points and multiply that by the inverse of the sample rate
    data_length = len(note_data)
    recording_time = data_length / sample_rate

    # Finding the position of the maximum in the amplitude array
    maximum_amplitude_position = np.argmax(note_data)

    # We want to use the set up the zoomed in section of the plot by creating a partial amount of the 
    # orriginal x values. We will use the maximimum as the beggining of the code.
    x_partial = np.linspace(maximum_amplitude_position, maximum_amplitude_position + 999, 1000)
    x_partial = x_partial.astype(int)       # Converts the vlaues in the x axis to integers to be used as an index

    # Provides the y values for the input of x partial values
    y_partial = note_data[x_partial]

    # The standard deviation needs to be calculated for providing a minimum heigh for the peaks
    std = np.std(np.abs(y_partial))

    # peak_locations_positive, _ = find_peaks(y_partial, height = (std * 10))
    peak_locations, _ = find_peaks(-y_partial, height = (std * 2))

    # This for loop finds the distance between the peaks and appends them to a array
    for iter in range(len(peak_locations)):

        if iter == 0:
            distances = np.array(peak_locations[iter + 1] - peak_locations[iter])
        if iter == len(peak_locations) - 1:
            break
        appendable_distance = peak_locations[iter + 1] - peak_locations[iter]
        np.append(distances, appendable_distance)

    # I will first take the peak data that was just generated and find the average distance between the points.
    distance_average = np.average(distances)

    # Time between peaks is equal to the average distance divided by the sample rate
    time_between_peaks = distance_average / sample_rate

    # This is the definition of a frequency
    frequency = 1 / time_between_peaks

    # This is the relative file path for the csv file
    translation = '../../data/musical-notes/note-frequencies-reference.csv'

    # Generate a dataframe containing the CSV translation file
    note_frequency_df = pd.read_csv(translation, skiprows=1)

    # takes the data frame and pulls out the frequency column
    # converts the data frame to an array
    note_frequency_freq = note_frequency_df['Hz'].to_numpy(dtype=float)
    note_frequency_array = note_frequency_df.to_numpy()

    # pre develop a minimum array
    minimums = np.array([])

    # this finds the note closest to the frequency found by subtracting each frequency to the subsequent
    # frequency description, and developing a list of minimums
    for i in range(len(note_frequency_freq)):

        appendable_min = abs(frequency - note_frequency_freq[i])

        minimums = np.append(minimums, appendable_min)

    # Find the index of the smallest difference
    minimum_position = np.argmin(minimums)

    # Find the corresponding musical note
    note_name = note_frequency_array[minimum_position, 0]

    # Prints out results to the terminal
    print()
    print(name_of_the_file)
    print("The note played is", note_name)

    
# Use function on all five .wav files to print results to terminal
listen(note_1)
listen(note_2)
listen(note_3)
listen(note_4)
listen(note_5)
print('\n')