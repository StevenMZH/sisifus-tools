import os
import shutil
import re

from sisifus_tools.internal.messages import info_message, success_message, warning_message, error_message

class FILE:
    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path)

    # Basic File Operations
    def create(self, content="", replace=False):
        """
        Create a new file at self.path with the given content.
        If the file already exists and replace is False, do nothing.
        """
        dirpath = os.path.dirname(self.path)
        if dirpath:
            os.makedirs(dirpath, exist_ok=True)
        if os.path.exists(self.path) and not replace:
            info_message(f"{self.path} already exists (No changes made)")
            return
        with open(self.path, 'w', encoding='utf-8') as f:
            f.write(content)
        if replace:
            success_message(f"{self.path} Overwritten")
        else:
            success_message(f"{self.path} Created")

    def content(self, in_lines=False):
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                if in_lines:
                    return f.readlines()
                return f.read()
        except FileNotFoundError:
            warning_message(f"'File '{self.path}' not found.")

    def post(self, content, is_path=True):
        """
        Write content to self.path. If is_path is True, content is a file path to copy from.
        Otherwise, content is raw string content to write.
        """
        dirpath = os.path.dirname(self.path)
        if dirpath:
            os.makedirs(dirpath, exist_ok=True)
        if is_path:
            shutil.copyfile(content, self.path)
        else:
            with open(self.path, 'w', encoding='utf-8') as f:
                f.write(content)
        success_message(f"{self.path} Updated")

    def append(self, content, is_path=True):
        """
        Append content to self.path. If is_path is True, content is a file path to read from.
        Otherwise, content is a string to append directly.
        """
        dirpath = os.path.dirname(self.path)
        if dirpath:
            os.makedirs(dirpath, exist_ok=True)
        if is_path:
            with open(content, 'r', encoding='utf-8') as f:
                content_data = f.read()
        else:
            content_data = content
        with open(self.path, 'a', encoding='utf-8') as f:
            f.write(content_data + '\n')
        success_message(f"{self.path} Updated")

    def delete(self):
        """
        Delete the file at self.path if it exists.
        """
        if os.path.exists(self.path):
            os.remove(self.path)
            success_message(f"{self.path} deleted")
        else:
            warning_message(f"File '{self.path}' does not exist (nothing to delete)")


    # Insertions 
    def insert_after(self, match, content, use_regex=True):
        """Insert content after the line or block matching 'match'."""
        file_text = self.content(in_lines=False)
        inserted = False

        if use_regex:
            pattern = re.compile(match, flags=re.DOTALL)
            match_obj = pattern.search(file_text)
            if match_obj:
                end = match_obj.end()
                file_text = file_text[:end] + '\n' + content + file_text[end:]
                inserted = True
        else:
            index = file_text.find(match)
            if index != -1:
                end = index + len(match)
                file_text = file_text[:end] + '\n' + content + file_text[end:]
                inserted = True

        if inserted:
            with open(self.path, 'w', encoding='utf-8') as f:
                f.write(file_text)
            success_message(f"{self.path} Updated")
        else:
            info_message(f"No match found in {self.path} for insert action")

    def insert_before(self, match, content, use_regex=True):
        """Insert content before the line or block matching 'match'."""
        file_text = self.content(in_lines=False)
        inserted = False

        if use_regex:
            pattern = re.compile(match, flags=re.DOTALL)
            match_obj = pattern.search(file_text)
            if match_obj:
                start = match_obj.start()
                file_text = file_text[:start] + content + '\n' + file_text[start:]
                inserted = True
        else:
            index = file_text.find(match)
            if index != -1:
                file_text = file_text[:index] + content + '\n' + file_text[index:]
                inserted = True

        if inserted:
            with open(self.path, 'w', encoding='utf-8') as f:
                f.write(file_text)
            success_message(f"{self.path} Updated")
        else:
            info_message(f"No match found in {self.path} for insert action")

    def replace_block(self, match_pattern, content, use_regex=True):
        """Replace a multiline block that matches a regex pattern with new content."""
        file_text = self.content(in_lines=False)
        replaced = False

        if use_regex:
            new_text, count = re.subn(match_pattern, content, file_text, flags=re.DOTALL)
            replaced = count > 0
        else:
            # Solo reemplazo literal sin regex
            if match_pattern in file_text:
                new_text = file_text.replace(match_pattern, content)
                replaced = True
            else:
                new_text = file_text

        if replaced:
            with open(self.path, 'w', encoding='utf-8') as f:
                f.write(new_text)
            success_message(f"{self.path} Updated")
        else:
            info_message(f"No match found in {self.path} for block replacement")

    # inside
    def _apply_indentation(self, base_line: str, content: str) -> str:
        """Aplica la indentación del bloque base al contenido línea por línea."""
        indentation = re.match(r"(\s*)", base_line).group(1)
        return "\n".join(indentation + line if line.strip() else line for line in content.splitlines())

    def insert_inside_top(self, opening_pattern, content, use_regex=True):
        """Inserta contenido después de una apertura de bloque, aplicando la indentación adecuada."""
        lines = self.content(in_lines=True)
        new_lines = []
        inserted = False

        for i, line in enumerate(lines):
            if (use_regex and re.search(opening_pattern, line)) or (not use_regex and opening_pattern in line):
                new_lines.append(line)
                indented_content = self._apply_indentation(line, content)
                new_lines.append(indented_content + '\n')
                new_lines.extend(lines[i+1:])
                inserted = True
                break
            new_lines.append(line)

        if inserted:
            with open(self.path, 'w', encoding='utf-8') as f:
                f.writelines(new_lines)
            success_message(f"{self.path} Updated (inside top)")
        else:
            info_message(f"No match found in {self.path} for insert_inside_top")

    def insert_inside_bottom(self, closing_pattern, content, use_regex=True):
        """Inserta contenido antes del cierre de un bloque, aplicando la indentación adecuada."""
        lines = self.content(in_lines=True)
        new_lines = []
        inserted = False

        for i, line in enumerate(lines):
            if (use_regex and re.search(closing_pattern, line)) or (not use_regex and closing_pattern in line):
                indented_content = self._apply_indentation(line, content)
                new_lines.append(indented_content + '\n')
                new_lines.append(line)
                new_lines.extend(lines[i+1:])
                inserted = True
                break
            new_lines.append(line)

        if inserted:
            with open(self.path, 'w', encoding='utf-8') as f:
                f.writelines(new_lines)
            success_message(f"{self.path} Updated (inside bottom)")
        else:
            info_message(f"No match found in {self.path} for insert_inside_bottom")


    # Vars
    def replace_variables(self, variables: dict) -> str:
        """Replace variables in a string content with the provided values."""
        try:
            content = self.content()
            for key, value in variables.items():
                content = content.replace(f"{{{{{key}}}}}", str(value))
            return content
        except Exception as e:
            error_message(f"\n\n{e}", "Error replacing variables in content")
            return       
                

 