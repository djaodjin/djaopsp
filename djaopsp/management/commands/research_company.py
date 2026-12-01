# Copyright (c) 2026, DjaoDjin inc.
# see LICENSE.
"""Research one company or the relationship between two companies."""
import getpass
import json
import os
import sys

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from ...company_research import (
    research_company, research_company_relationship)


class Command(BaseCommand):
    help = 'Research one company or compare two companies and print the result as JSON.'

    def add_arguments(self, parser):
        parser.add_argument('company_a')
        parser.add_argument('company_b', nargs='?',
            help='Optional second company to compare with the first.')

    def handle(self, *args, **options):
        if not settings.OPENROUTER_API_KEY:
            api_key = os.getenv('OPENROUTER_API_KEY', '')
            if not api_key and sys.stdin.isatty():
                api_key = getpass.getpass('OPENROUTER_API_KEY (input hidden; press Enter): ')
            settings.OPENROUTER_API_KEY = api_key

        self.stderr.write('Researching with %s via OpenRouter...' % settings.COMPANY_RESEARCH_MODEL)
        try:
            if options['company_b'] is None:
                result = research_company(options['company_a'])
            else:
                result = research_company_relationship(
                    options['company_a'], options['company_b'])
        except Exception as err:
            raise CommandError(str(err)) from err
        except KeyboardInterrupt as err:
            raise CommandError('Research interrupted.') from err
        self.stdout.write(json.dumps(result, indent=2, sort_keys=True))
