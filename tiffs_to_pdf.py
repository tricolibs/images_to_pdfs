import os
import csv
import sys
from datetime import datetime, date
import img2pdf
import ghostscript
import shutil


pdfs_created = []

# delete the full-size pdf, replace with compressed pdf, and move from local computer to the destination folder
def move_pdf(local_pdf_filename, pdf_filename_compressed, dir):
	if os.path.exists(local_pdf_filename):
		os.remove(local_pdf_filename)
		os.rename(pdf_filename_compressed, local_pdf_filename)
		shutil.move(local_pdf_filename, dir)

		new_pdf_location = os.path.join(dir, os.path.basename(local_pdf_filename))
		print(f"You created this pdf : {new_pdf_location} ")
		pdfs_created.append(new_pdf_location)
	else:
		print("!!!!!!! Warning !!!!!!!!!")
		print(f"Unable to create {local_pdf_filename}")
		print("!!!!!!!!!!!!!!!!!!!!!!!!!")


# compress pdf using ghostscript
# This is adapted from https://gist.github.com/ahmed-musallam/27de7d7c5ac68ecbd1ed65b6b48416f9
def compress_pdf(local_pdf_filename, dir):
	pdf_filename_compressed = os.path.splitext(local_pdf_filename)[0] + "_compressed.pdf"
	args = [
		"-q",
		"-dNOPAUSE",
		"-dBatch",
		"-dSAFER",
		"-sDEVICE=pdfwrite",
		"-dCompatibilityLevel=1.3",
		"-dPDFSETTINGS=/default",
		"-dColorImageDownSampleType=/Bicubic",
		"-dColorImageResolution=144",
		"-dGrayImageDownsampleType=/Bicubic", 
		"-dGrayImageResolution=144", 
		"-dMonoImageDownsampleType=/Bicubic", 
		"-dMonoImageResolution=144",
		"-sOutputFile=" + pdf_filename_compressed,
		local_pdf_filename
	]

	ghostscript.Ghostscript(*args)	

	move_pdf(local_pdf_filename, pdf_filename_compressed, dir)


# create pdfs with img2pdf
def to_pdf(tiff_files, local_pdf_filename, dir):
	with open(local_pdf_filename, "wb") as f:
		f.write(img2pdf.convert(tiff_files, first_frame_only=True, nodate=True))
	compress_pdf(local_pdf_filename, dir)


# if there are tiff files, sort them and call the to_pdf function
def process_tiff_files(tiff_files, dir):
	print("*****************************")
	print(f"Checking the {dir} directory for tiff files")
	num_of_tiffs = len(tiff_files)
	# create a pdf_filename based on the directory of tiffs, this will be the 
	# final destination
	pdf_filename = os.path.join(dir, os.path.split(dir)[1]+'.pdf')
	#check to see if pdf_filename exists, if it does, do not overwrite.
	# instead, create a new pdf_filename by adding a number to the end
	i=0
	while os.path.exists(pdf_filename):
		i+=1
		pdf_filename = os.path.join(dir, os.path.split(dir)[1]+'_'+str(i)+'.pdf')
	# create a local pdf filename; to prevent networking errors, the pdf will first be saved to your local drive
	local_pdf_filename = os.path.join(os.getcwd(), os.path.basename(pdf_filename))
	if num_of_tiffs > 0:
			tiff_files.sort()
			to_pdf(tiff_files, local_pdf_filename, dir)
	else:
		print("There aren't any tiff files in ", dir)

# given a directory, look in all of the nested directories for tiff files and add
# them to a list
def find_tiffs(filepath):
	for root, dirs, files in os.walk(filepath):
		tiff_files = []
		# look in all of the nested directories for tiff files
		for file in files:
			if file.lower().endswith(".tif") or file.lower().endswith(".tiff"):
				tiff_path = os.path.join(root, file)
				tiff_files.append(tiff_path)
		process_tiff_files(tiff_files, root)
				


# given a csv with a list of directories, run find_tiffs
# the csv should have only one column without a header that includes the full path to the directories
def read_csv(filepath):
	with open(filepath, mode='r') as file:
		csvFile = csv.reader(file)
		directories = list(csvFile)
		# check the csv first to make sure that the directories exist
		for dir in directories:
			if not os.path.exists(dir[0]):
				sys.exit(f"{dir} does not exist. Please check your CSV.")
		for dir in directories:
			find_tiffs(dir[0])

# get csv file path argument from command line
if len(sys.argv) > 1:
	read_csv(sys.argv[1])
else:
	print("Usage: ptyhon3 [path_to/tiffs_to_pdf.py] [csv_path]")

# create report that saves to current directory
def create_report(pdfs_created):
	if len(pdfs_created) > 0:
		current_dir = os.getcwd()
		today = str(date.today())
		exact_time = str(datetime.now())
		report_file_name = today + '_tiff_to_pdf_report.txt'
		report_path = os.path.join(current_dir, report_file_name)
		with open(report_path, 'a') as f:
			writer = csv.writer(f)
			writer.writerow(['*******************'])
			row = [f"PDFs created at {exact_time}"]
			writer.writerow(row)
			writer.writerow(['*******************'])
			for pdf in pdfs_created:
				writer.writerow([pdf])
		print("**********************")
		print("A report has been saved here: ", report_path)

create_report(pdfs_created)


