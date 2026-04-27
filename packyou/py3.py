# -*- coding: utf-8 -*-
import os
import sys
import logging
from pathlib import Path

from importlib.abc import SourceLoader, MetaPathFinder

import requests
from git import Repo

from packyou import find_module_path_in_cloned_repos


MODULES_PATH = str(Path(__file__).parent)
GITHUB_REPOSITORIES_DIRECTORY = str(Path(MODULES_PATH) / 'github')
LOGGER = logging.getLogger(__name__)


class GithubFinderAbc(MetaPathFinder):

    def check_username_available(self, username):
        """
            Sometimes github has a - in the username or repository name.
            The - can't be used in the import statement.
        """
        pass

    def check_repository_available(self, username, repository_name):
        pass


class GithubLoader(SourceLoader):

    def __init__(self, fullname, path, repo_url=None):
        self.github_token = token = os.environ.get("GITHUB_TOKEN")

        if not token:
            self.repo_url = repo_url
        else:
            base = repo_url[len("https://"):]
            self.repo_url = f"https://{token}:x-oauth-basic@{base}"

        self.name = fullname
        if path:
            self.path = path[0]
        self.username = None
        self.repository_name = None
        self.root_module = None

    def clone_github_repo(self):
        """
            Clones a github repo with a username and repository_name
        """
        pass

    def get_data(self, path):
        pass

    def get_filename(self, fullname):
        pass

    def load_module(self, fullname):
        """
            Given a name it will load the module from github.
            When the project is not locally stored it will clone the
            repo from github.
        """
        pass


class GithubFinder(GithubFinderAbc):
    """
        Import hook that will allow to import from the specific loader.
    """
    def find_module_in_cloned_repos(self, fullname):
        pass

    def find_spec(self, fullname, paths, target=None):
        pass


sys.meta_path = [GithubFinder()] + sys.meta_path
