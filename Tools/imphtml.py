"""
htmlwriter.py

General writer classes for Impression documents.
"""

import fonts, fontsubs, impression, string


class WriterError(Exception):

    pass


def clean_string(s):

    new = ''

    for i in s:

        if ord(i) >= 32:

            new = new + i

    return new


# A style to provide the default style attributes which the base style in many documents fails to provide.

class UnderBaseStyle:

    background_colour = impression.RGBTColour( 255, 255, 255, 255 )


class Text:

    def __init__(self, text, y1, y2, style):

        self.text = text
        self.y1 = y1
        self.y2 = y2
        self.style = style

        font_name, font_h = style.font_name, style.font_size
        font_w = font_h * (style.aspect_ratio / 100.0)

        self.font = font_name
        self.font_width = font_w
        self.font_height = font_h

        # Create a font instance.
        try:
            self.font = fonts.Font(font_name, font_w, font_h)

        except fonts.FontError:

            # It would be useful to introduce a fallback option to cover this situation.
            raise
        #print self.font

    def width(self):

        return self.font.string_width(self.text)


class Space(Text):

    def __init__(self, style):

        Text.__init__(self, ' ', 0.0, 0.0, style)

class HSpace:

    def __init__(self, value, style):

        self.value = value
        self.style = style

    def width(self):

        return self.value

class Kern:

    def __init__(self, hkern, vkern, style):

        self.hkern = hkern
        self.vkern = vkern
        self.style = style

    def width(self):

        return self.hkern


class HTMLLine:

    def write_line(self, writer, first_line, trailing):

        """write_line(writer, first_line, trailing)
        \r
        \r writer:      The instance of the Writer class which created this object.
        \r              This reference is often needed because the Writer object will
        \r              maintain lists of required fonts and other information.
        \r
        \r first_line:  A flag which indicates whether this line is the first
        \r              in a paragraph.
        \r
        \r trailing:    A flag which indicates whether this line is the last
        \r              in a paragraph.
        \r
        \r
        \rThis subclass will:
        \r
        \r - Add the items in the text list (self.text_list) to the writer
        \r   object's output stream with appropriate markup.
        \r
        \r - Add underline and strikeout markup where relevant.
        \r
        \r - Add horizontal and vertical rule-offs where relevant.
        \r
        \r - Add the line container to the container object passed as a parameter
        \r   to this method.
        """
        
        # Convert the coordinates of this object to native coordinates for
        # later use.
        
        # Find the alignment of the text line using the paragraph information
        # stored in the writer object.
        left_margin, right_margin, align_style = \
            self.find_text_placement(first_line, trailing)
        
        # Horizontal distributution of text on the baseline is performed
        # by the browser.
        align = align_style.justification
        
        # Add the items in the text list to the line group.
        
        for item in self.text_list:
        
            if isinstance(item, writer.Text):
            
                # Create some text.
                pass



class HTMLWriter(writer):

    def format_output(self, text):
    
        pass
    
    def write_output(self, text):
    
        pass
    
    def write_line(self, line_object):

        # The way the writer deals with the line object depends on the output
        # format. By default, just pass the writer object to the write_line
        # method of the line_object and let it discover the information it
        # needs.
        
        # Write the line using the line object specified, passing this object
        # to the line object to use for formatting and writing output.
        line_object.write_line(self.writer, self.first_line, self.trailing)
