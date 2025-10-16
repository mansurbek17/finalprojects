from ..models import *
from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from django.db.models import Q
from django.core.exceptions import ValidationError