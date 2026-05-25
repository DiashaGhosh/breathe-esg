import pandas as pd

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import (
    Organization,
    DataSource,
    EmissionRecord,
    AuditLog,
)

from .serializers import EmissionRecordSerializer


@api_view(['GET'])
def pull_travel_data(request):

    org, _ = Organization.objects.get_or_create(name='Demo Company')

    source = DataSource.objects.create(
        organization=org,
        source_type='TRAVEL'
    )

    travel_data = [
        {
            'from_airport': 'CCU',
            'to_airport': 'BLR',
            'distance_km': 1560,
            'class': 'Economy'
        },
        {
            'from_airport': 'DEL',
            'to_airport': 'BOM',
            'distance_km': 1140,
            'class': 'Business'
        }
    ]

    for trip in travel_data:

        emissions = trip['distance_km'] * 0.09

        EmissionRecord.objects.create(
            organization=org,
            source=source,
            activity_type='Flight Travel',
            category='Scope3',
            quantity=trip['distance_km'],
            unit='km',
            emissions_kg_co2e=emissions,
            status='PENDING'
        )

    return Response({'message': 'Travel data imported'})


@api_view(['GET'])
def get_records(request):

    records = EmissionRecord.objects.all().order_by('-created_at')

    serializer = EmissionRecordSerializer(records, many=True)

    return Response(serializer.data)


@api_view(['POST'])
def approve_record(request, pk):

    record = EmissionRecord.objects.get(id=pk)

    old_status = record.status

    record.status = 'APPROVED'
    record.save()

    AuditLog.objects.create(
        emission_record=record,
        action='Approved record',
        old_status=old_status,
        new_status='APPROVED'
    )

    return Response({'message': 'Record approved'})