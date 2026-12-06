from pathlib import Path
import re


PARAMETERS = ('x', 'e1', 'e2', 'e3', 'e4')
PARAMETER_SET = set(PARAMETERS)
PARAMETER_ARGUMENTS = ' '.join(PARAMETERS)
PARAMETER_DECLARATION = ', '.join(PARAMETERS) + ': R'
MODULE_MEMBERS = re.compile(r'(?<![@\w.])(?:S|D|Q|Sum|C|Maps|Rings|E|N|NO|I|F|FL)\.')
NAME = re.compile(r'(?<![@\w.])[A-Za-z][A-Za-z0-9_]*\b')
DEFINITION = re.compile(r'(\\definition ([A-Za-z][A-Za-z0-9_]*))(: .+)')
INTERNAL_NAME = re.compile(r'[vh][0-9]+\Z')


def qualify_module_members(source: str) -> str:
    return MODULE_MEMBERS.sub(lambda member: '@' + member[0], source)


def write_polynomial_certificate(directory: Path, family: str, source: str) -> None:
    header, *lines = source.splitlines()
    imports = [header, f'\\import {{ @{family}Terms[] \\as Certificate }};']
    terms = []
    dependent = set()

    for line in lines:
        match = DEFINITION.fullmatch(line)
        if match is None:
            terms.append(line)
            continue

        declaration, name, body = match.groups()
        body = qualify_module_members(body)
        names = set(NAME.findall(body))
        if names & (PARAMETER_SET | dependent):
            declaration += f'[{PARAMETER_DECLARATION}]'
            body = NAME.sub(
                lambda token: f'({token[0]} {PARAMETER_ARGUMENTS})' if token[0] in dependent else token[0],
                body,
            )
            dependent.add(name)
        terms.append(declaration + body)

        if not INTERNAL_NAME.fullmatch(name):
            arguments = ' ' + PARAMETER_ARGUMENTS if name in dependent else ''
            imports.append(f'\\definition {name}: _ := @Certificate.{name}{arguments};')

    (directory / f'{family}Terms.ref').write_text('\n'.join(terms) + '\n')
    (directory / f'{family}.ref').write_text('\n'.join(imports) + '\n')
