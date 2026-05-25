from django.db import models


class Organization(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class DataSource(models.Model):

    SOURCE_CHOICES = [
        ('SAP', 'SAP'),
        ('UTILITY', 'UTILITY'),
        ('TRAVEL', 'TRAVEL'),
    ]

    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    source_type = models.CharField(max_length=20, choices=SOURCE_CHOICES)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.source_type


class EmissionRecord(models.Model):

    STATUS_CHOICES = [
        ('PENDING', 'PENDING'),
        ('FLAGGED', 'FLAGGED'),
        ('APPROVED', 'APPROVED'),
        ('LOCKED', 'LOCKED'),
    ]

    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    source = models.ForeignKey(DataSource, on_delete=models.CASCADE)

    activity_type = models.CharField(max_length=100)
    category = models.CharField(max_length=50)

    quantity = models.FloatField()
    unit = models.CharField(max_length=50)

    emissions_kg_co2e = models.FloatField()

    suspicious_reason = models.TextField(blank=True, null=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.activity_type


class AuditLog(models.Model):

    emission_record = models.ForeignKey(EmissionRecord, on_delete=models.CASCADE)

    action = models.CharField(max_length=100)

    old_status = models.CharField(max_length=50, blank=True, null=True)
    new_status = models.CharField(max_length=50)

    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.action