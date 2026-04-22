# -*- coding: utf-8 -*-

import collections
import json

from . import geobuf_pb2


class Decoder:
    geometry_types = ('Point', 'MultiPoint', 'LineString', 'MultiLineString',
                      'Polygon', 'MultiPolygon', 'GeometryCollection')

    def __init__(self):
        self.data: geobuf_pb2.Data = geobuf_pb2.Data()
        self.e: int = 1
        self.dim: int = 2

    def decode(self, data_str: bytes):

        pass

    def decode_feature_collection(self, feature_collection):
        pass

    def decode_feature(self, feature):
        pass

    def decode_properties(self, props, values, dest=None):
        pass

    @staticmethod
    def decode_id(obj, obj_json):
        pass

    def decode_geometry(self, geometry):
        pass

    def decode_coord(self, coord):
        pass

    def decode_point(self, coords):
        pass

    def decode_line(self, coords, is_closed=False):
        pass

    def decode_multi_line(self, geometry, is_closed=False):
        pass

    def decode_multi_polygon(self, geometry):
        pass
