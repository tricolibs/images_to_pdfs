This program requires that you have installed ImageMagick
https://imagemagick.org/script/download.php. On Mac, if you have homebrew, you can do `brew install imagemagick`

To run, put the full paths of the collections into a csv file. Do not include headers. See example.csv in this repository for what the csv should look like.

Then call the program in your terminal like so `python3 [path_to_program] [path_to_csv]` For example, on my computer, the commanad might look like `python3 /Users/lpenland/projects/tiffs_to_pdfs/tiffs_to_pdf.py /Users/lpenland/projects/tiffs_to_pdfs/example.csv`

It will give you progress updates in your terminal, and when it is finished running it will generate a report with a list of the pdfs that it created.

This program works by looking in a directory from the csv that you give it, finding tiffs, adding those tiffs to a multi-page pdf, and saving the pdf in the directory. The program is capable of finding nested directories and doing the same steps outlined above. 