import os
import csv
import sys
from datetime import datetime, date
import img2pdf
import ghostscript


pdfs_created = []

# compress pdf using ghostscript
# This is adapted from https://gist.github.com/ahmed-musallam/27de7d7c5ac68ecbd1ed65b6b48416f9
def compress_pdf(pdf_filename):
	pdf_filename_compressed = os.path.splitext(pdf_filename)[0] + "_compressed.pdf"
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
		pdf_filename
	]

	ghostscript.Ghostscript(*args)	

	# delete the full-size pdf and replace with compressed pdf
	if os.path.exists(pdf_filename):
		os.remove(pdf_filename)
		os.rename(pdf_filename_compressed, pdf_filename)
		print(f"You created this pdf : {pdf_filename} ")
		pdfs_created.append(pdf_filename)
	else:
		print("!!!!!!! Warning !!!!!!!!!")
		print(f"Unable to create {pdf_filename}")
		print("!!!!!!!!!!!!!!!!!!!!!!!!!")


# create pdfs with imagemagick
def magick(tiff_files, pdf_filename, num_of_tiffs, dir):
	#os.system('magick ' + tiff_files_string + ' ' + f'"{pdf_filename}"')
	with open(pdf_filename, "wb") as f:
		f.write(img2pdf.convert(tiff_files, first_frame_only=True, nodate=True))
	compress_pdf(pdf_filename)


# if there are tiff files, sort them, build a string, and call the magick function
# note: building a string from the sorted array was the only way that I could figure out how to 
# include the variety of tiff extensions that might be found and to keep the images in order
def process_tiff_files(tiff_files, pdf_filename, dir):
	print("*****************************")
	print(f"Checking the {dir} directory for tiff files")
	num_of_tiffs = len(tiff_files)
	if num_of_tiffs > 0:
			tiff_files.sort()
			magick(tiff_files, pdf_filename, num_of_tiffs, dir)
	else:
		print("There aren't any tiff files in ", dir)

# given a directory, look in all of the nested directories for tiff files and add
# them to a list
def find_tiffs(filepath):
	for root, dirs, files in os.walk(filepath):
		tiff_files = []
		pdf_filename = os.path.join(root, os.path.split(root)[1]+'.pdf')
		#check to see if pdf_filename exists, if it does, do not overwrite.
		# instead, create a new pdf_filename by adding a number to the end
		i=0
		while os.path.exists(pdf_filename):
			i+=1
			pdf_filename = os.path.join(root, os.path.split(root)[1]+'_'+str(i)+'.pdf')
		# look in all of the nested directories for tiff files
		for file in files:
			if file.lower().endswith(".tif") or file.lower().endswith(".tiff"):
				tiff_path = os.path.join(root, file)
				tiff_files.append(tiff_path)
		process_tiff_files(tiff_files, pdf_filename, root)
				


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


