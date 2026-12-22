# -*- coding: utf-8 -*-
# Python

"""Copyright (c) Alexander Fedotov.
This source code is licensed under the license found in the
LICENSE file in the root directory of this source tree.
"""
import sys
from os import environ, path
from .githf import fetch_instructions
from .utilities import (plato_text_to_muj,
                        plato_text_to_mpuj,
                        plato_text_to_cmj,
                        llm_soup_to_text)


def machine(plato_text, config, **kwargs):
    """
    """
    # Fetch the confidential system prompt, name is for a checkup.
    name, system_prompt, rubrics = fetch_instructions(config)

    # Load an appropriate library and query the API.
    provider = config.provider
    api_key  = config.provider_api_key
    model    = config.model
    
    if provider == 'OpenAI':
        # Transform plato_text to MUJ format
        messages = plato_text_to_muj(plato_text=plato_text,
                                     machine_name=name)
        # Call OpenAI API
        environ['OPENAI_API_KEY'] = api_key
        environ['OPENAI_DEFAULT_MODEL'] = model

        try:
            from .providers import openai
        except ImportError:
            print("openai module is missing.", file=sys.stderr)
            sys.exit(1)
            
        thoughts, text = openai.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'Tinker':
        # Transform plato_text to CMJ format because it undersands 'name'
        messages = plato_text_to_cmj(plato_text=plato_text,
                                     machine_name=name)
        # Call OpenAI API
        environ['TINKER_API_KEY'] = api_key
        environ['TINKER_DEFAULT_MODEL'] = model
        try:
            from .providers import tinker
        except ImportError:
            print("openai module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = tinker.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'Chinf':
        # Transform plato_text to CMJ format
        messages = plato_text_to_cmj(plato_text=plato_text,
                                     machine_name=name)
        # Call Chinf API
        environ['CHINF_API_KEY'] = api_key
        environ['CHINF_DEFAULT_MODEL'] = model

        try:
            from .providers import chinf

        except ImportError:
            print("chinf module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = chinf.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'Gemini':
        # Transform plato_text to MPUJ format
        messages = plato_text_to_mpuj(plato_text=plato_text,
                                     machine_name=name)
        # Call Gemini API
        environ['GEMINI_API_KEY'] = api_key
        environ['GEMINI_DEFAULT_MODEL'] = model
        try:
            from .providers import castor_pollux
        except ImportError:
            print("No module castor-pollux", file=sys.stderr)
            sys.exit(1)
            
        thoughts, text = castor_pollux.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'Anthropic':
        # Transform plato_text to MUJ format
        messages = plato_text_to_muj(plato_text=plato_text,
                                     machine_name=name)

        # Call the Anthropic API via electroid
        environ['ANTHROPIC_API_KEY'] = api_key
        environ['ANTHROPIC_DEFAULT_MODEL'] = model

        try:
            from .providers import electroid
        except ImportError:
            print("no electroid module", file=sys.stderr)
            sys.exit(1)
            
        text, thoughts = electroid.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )
        return text, thoughts

    elif provider == 'Groq':
        # Transform plato_text to MUJ format
        messages = plato_text_to_muj(plato_text=plato_text,
                                     machine_name=name)
        # Call OpenAI API via opehaina
        environ['GROQ_API_KEY'] = api_key
        try:
            from .providers import qrog
        except ImportError:
            print("openai module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = qrog.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'Xai':
        # Transform plato_text to MUJ format
        messages = plato_text_to_muj(plato_text=plato_text,
                                     machine_name=name)
        # Call OpenAI API via opehaina
        environ['XAI_API_KEY'] = api_key
        environ['XAI_DEFAULT_MODEL'] = model
        try:
            from .providers import strangelove
        except ImportError:
            print("openai module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = strangelove.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'DepSek':
        # Transform plato_text to CMJ format because it understnds 'name'
        messages = plato_text_to_cmj(plato_text=plato_text,
                                     machine_name=name)
        # Call DeepSeek via depsek
        environ['DEPSEK_API_KEY'] = api_key
        environ['DEPSEK_DEFAULT_MODEL'] = model
        try:
            from .providers import depsek
        except ImportError:
            print("openai module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = depsek.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'OpenRo':
        # Transform plato_text to CMJ format because it understnds 'name'
        messages = plato_text_to_cmj(plato_text=plato_text,
                                     machine_name=name)
        # Call OpenRouter API
        environ['OPENRO_API_KEY'] = api_key
        environ['OPENRO_DEFAULT_MODEL'] = model

        try:
            from .providers import openro
        except ImportError:
            print("openro module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = openro.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'Baseten':
        # Transform plato_text to CMJ format
        messages = plato_text_to_cmj(plato_text=plato_text,
                                     machine_name=name)
        # Call OpenAI API via opehaina
        environ['BASETEN_API_KEY'] = api_key
        try:
            from .providers import basta
        except ImportError:
            print("openai module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = basta.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'MetAI':
        # Transform plato_text to CMJ format
        messages = plato_text_to_cmj(plato_text=plato_text,
                                     machine_name=name)
        # Call OpenAI API via opehaina
        environ['METAI_API_KEY'] = api_key
        environ['METAI_DEFAULT_MODEL'] = model
        try:
            from .providers import metai
        except ImportError:
            print("metai module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = metai.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text

    elif provider == 'Fireworks':
        # Transform plato_text to MUJ format
        messages = plato_text_to_muj(plato_text=plato_text,
                                     machine_name=name)
        # Call Fireworks API
        environ['FIREWORKS_API_KEY'] = api_key
        environ['FIREWORKS_DEFAULT_MODEL'] = model

        try:
            from .providers import fireworks
        except ImportError:
            print("The Illuminati module is missing.", file=sys.stderr)
            sys.exit(1)

        thoughts, text = fireworks.respond(
            messages=messages,
            instructions=system_prompt,
            **kwargs
        )

        thoughts = llm_soup_to_text(thoughts)
        return thoughts, text


if __name__ == '__main__':
    print('You have launched main')
