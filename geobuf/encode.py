# -*- coding: utf-8 -*-

import collections
import json

from typing import Mapping
import six

from . import geobuf_pb2


class Encoder:
    geometry_types = {
        'Point': 0,
        'MultiPoint': 1,
        'LineString': 2,
        'MultiLineString': 3,
        'Polygon': 4,
        'MultiPolygon': 5,
        'GeometryCollection': 6,
    }

    def __init__(self):
        self.json: Mapping = dict()
        self.data: geobuf_pb2.Data = geobuf_pb2.Data()
        self.precision: int = 6
        self.dim: int = 2
        self.e: int = pow(10, self.precision)
        self.keys = collections.OrderedDict()

    def encode(self, data_json: Mapping, precision: int = 6, dim: int = 2):
        pass

    def encode_feature_collection(self, feature_collection, feature_collection_json):
        pass

    def encode_feature(self, feature, feature_json):
        pass

    def encode_geometry(self, geometry, geometry_json):

        pass

    def encode_properties(self, obj, props_json):
        pass

    def encode_custom_properties(self, obj, obj_json, exclude):
        pass

    def encode_property(self, key, val, properties, values):
        pass

    @staticmethod
    def encode_int(val, value):
        pass

    @staticmethod
    def encode_id(obj, id):
        pass

    def add_coord(self, coords, coord):
        pass

    def add_point(self, coords, point):
        pass

    def add_line(self, coords, points, is_closed=False):
        pass

    def add_multi_line(self, geometry, lines, is_closed=False):
        pass

    def add_multi_polygon(self, geometry, polygons):
        pass
